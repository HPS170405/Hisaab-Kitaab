const RATE_WINDOW_MS = 60 * 1000;
const MAX_REQUESTS_PER_WINDOW = 20;
const rateBuckets = new Map();

function checkRateLimit(ip) {
  const now = Date.now();
  if (rateBuckets.size > 500) {
    for (const [k, entry] of rateBuckets) {
      if (now - entry.start > RATE_WINDOW_MS) rateBuckets.delete(k);
    }
  }
  const bucket = rateBuckets.get(ip);
  if (!bucket || now - bucket.start > RATE_WINDOW_MS) {
    rateBuckets.set(ip, { start: now, count: 1 });
    return { allowed: true, remaining: MAX_REQUESTS_PER_WINDOW - 1 };
  }
  if (bucket.count >= MAX_REQUESTS_PER_WINDOW) {
    const retryAfter = Math.max(1, Math.ceil((RATE_WINDOW_MS - (now - bucket.start)) / 1000));
    return { allowed: false, retryAfter };
  }
  bucket.count += 1;
  return { allowed: true, remaining: MAX_REQUESTS_PER_WINDOW - bucket.count };
}

module.exports = async function handler(req, res) {
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const fwd = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim();
  const clientIp = fwd || req.headers['x-real-ip'] || req.socket?.remoteAddress || 'unknown';
  const rl = checkRateLimit(clientIp);
  if (!rl.allowed) {
    res.setHeader('Retry-After', String(rl.retryAfter));
    return res.status(429).json({ error: 'Too many AI requests. Please wait a minute and try again.' });
  }

  const body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
  const systemPrompt = String(body.systemPrompt || '').slice(0, 2000);
  const userPrompt = String(body.userPrompt || '').slice(0, 2500);
  const maxTokens = Math.min(512, Math.max(64, Number(body.maxTokens) || 200));

  if (!userPrompt) {
    return res.status(400).json({ error: 'Missing userPrompt' });
  }

  const geminiKey = process.env.GEMINI_API_KEY || '';
  const groqKey = process.env.GROQ_API_KEY || '';
  const openRouterKey = process.env.OPENROUTER_API_KEY || '';
  const anthropicKey = process.env.ANTHROPIC_API_KEY || '';

  try {
    if (geminiKey) {
      for (const model of ['gemini-2.5-flash', 'gemini-2.0-flash']) {
        const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${encodeURIComponent(geminiKey)}`;
        const generationConfig = model.startsWith('gemini-2.5')
          ? { maxOutputTokens: Math.max(512, maxTokens), thinkingConfig: { thinkingBudget: 0 } }
          : { maxOutputTokens: Math.max(512, maxTokens) };

        const resp = await fetch(url, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            system_instruction: { parts: [{ text: systemPrompt }] },
            contents: [{ role: 'user', parts: [{ text: userPrompt }] }],
            generationConfig
          })
        });

        if (resp.status === 404) continue;
        if (!resp.ok) {
          return res.status(resp.status).json({ error: `Gemini upstream error ${resp.status}` });
        }
        const data = await resp.json();
        const text = (data?.candidates?.[0]?.content?.parts?.[0]?.text || '').trim();
        return res.status(200).json({ text, provider: 'Gemini' });
      }
      return res.status(502).json({ error: 'Gemini models unavailable' });
    }

    if (groqKey) {
      const resp = await fetch('https://api.groq.com/openai/v1/chat/completions', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${groqKey}`
        },
        body: JSON.stringify({
          model: 'llama-3.3-70b-versatile',
          max_tokens: maxTokens,
          messages: [
            { role: 'system', content: systemPrompt },
            { role: 'user', content: userPrompt }
          ]
        })
      });
      if (!resp.ok) return res.status(resp.status).json({ error: `Groq upstream error ${resp.status}` });
      const data = await resp.json();
      return res.status(200).json({ text: (data?.choices?.[0]?.message?.content || '').trim(), provider: 'Groq' });
    }

    if (openRouterKey) {
      const resp = await fetch('https://openrouter.ai/api/v1/chat/completions', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${openRouterKey}`
        },
        body: JSON.stringify({
          model: 'meta-llama/llama-3.3-70b-instruct:free',
          max_tokens: maxTokens,
          messages: [
            { role: 'system', content: systemPrompt },
            { role: 'user', content: userPrompt }
          ]
        })
      });
      if (!resp.ok) return res.status(resp.status).json({ error: `OpenRouter upstream error ${resp.status}` });
      const data = await resp.json();
      return res.status(200).json({ text: (data?.choices?.[0]?.message?.content || '').trim(), provider: 'OpenRouter' });
    }

    if (anthropicKey) {
      const resp = await fetch('https://api.anthropic.com/v1/messages', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'x-api-key': anthropicKey,
          'anthropic-version': '2023-06-01'
        },
        body: JSON.stringify({
          model: 'claude-3-5-sonnet-20241022',
          max_tokens: maxTokens,
          system: systemPrompt,
          messages: [{ role: 'user', content: userPrompt }]
        })
      });
      if (!resp.ok) return res.status(resp.status).json({ error: `Anthropic upstream error ${resp.status}` });
      const data = await resp.json();
      return res.status(200).json({ text: (data?.content?.[0]?.text || '').trim(), provider: 'Claude' });
    }

    return res.status(501).json({ error: 'No server LLM API key configured' });
  } catch (err) {
    return res.status(500).json({ error: err?.message || 'LLM proxy failure' });
  }
}
