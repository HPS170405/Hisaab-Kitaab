import json

with open("match_2019_final.json", encoding="utf-8") as f:
    match_balls = json.load(f)

with open("model.json", encoding="utf-8") as f:
    model_json = json.load(f)

html_template = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Hisaab Kitaaab — MI vs CSK Replay</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" />
  <style>
    :root {
      --bg-page: #eceff4;
      --bg-shell: #f4f5f7;
      --bg-card: #ffffff;
      --bg-sub: #f6f7f9;
      --bg-hover: #eef0f4;
      --text-primary: #111827;
      --text-secondary: #4b5563;
      --text-muted: #6b7280;
      --border: #e5e7eb;
      --border-strong: #d1d5db;
      --shadow-card: 0 1px 2px rgba(16, 24, 40, 0.04), 0 4px 12px rgba(16, 24, 40, 0.05);
      --shadow-dock: 0 -8px 28px rgba(16, 24, 40, 0.09);
      --bg-sticky: rgba(255, 255, 255, 0.90);
      --bg-dock: rgba(255, 255, 255, 0.94);

      --brand-red: #E5092D;
      --brand-red-deep: #9c0012;
      --header-bg: radial-gradient(110% 100% at 95% 0%, rgba(229, 9, 45, 0.24) 0%, transparent 55%), linear-gradient(135deg, #12161E 0%, #211017 58%, #3B0B17 100%);

      --you: #10B981;
      --you-bg: #eafaf4;
      --you-border: #a7f3d0;

      --rival: #FF8C42;
      --rival-bg: #fff4ec;
      --rival-border: #fed7aa;

      --mi-bg: #004ba0;
      --mi-fg: #ffffff;
      --csk-bg: #f9cd05;
      --csk-fg: #1b2230;

      --warn: #d97706;
      --warn-bg: #fffbeb;
      --danger: #E5092D;
      --danger-bg: #fff1f2;
    }

    @media (prefers-color-scheme: dark) {
      :root:not([data-theme="light"]) {
        --bg-page: #0B0E14;
        --bg-shell: #0B0E14;
        --bg-card: #161B22;
        --bg-sub: #1E242E;
        --bg-hover: #252D3A;
        --text-primary: #F3F4F6;
        --text-secondary: #B8C1CE;
        --text-muted: #8B95A5;
        --border: #262D3B;
        --border-strong: #343E50;
        --shadow-card: 0 2px 12px rgba(0, 0, 0, 0.36), inset 0 1px 0 rgba(255, 255, 255, 0.03);
        --shadow-dock: 0 -10px 32px rgba(0, 0, 0, 0.62);
        --bg-sticky: rgba(22, 27, 34, 0.90);
        --bg-dock: rgba(22, 27, 34, 0.94);

        --you: #10B981;
        --you-bg: rgba(16, 185, 129, 0.13);
        --you-border: rgba(16, 185, 129, 0.34);

        --rival: #FF8C42;
        --rival-bg: rgba(255, 140, 66, 0.13);
        --rival-border: rgba(255, 140, 66, 0.34);

        --warn: #f59e0b;
        --warn-bg: rgba(245, 158, 11, 0.14);
        --danger: #f43f5e;
        --danger-bg: rgba(244, 63, 94, 0.14);
      }
    }

    :root[data-theme="dark"] {
      --bg-page: #0B0E14;
      --bg-shell: #0B0E14;
      --bg-card: #161B22;
      --bg-sub: #1E242E;
      --bg-hover: #252D3A;
      --text-primary: #F3F4F6;
      --text-secondary: #B8C1CE;
      --text-muted: #8B95A5;
      --border: #262D3B;
      --border-strong: #343E50;
      --shadow-card: 0 2px 12px rgba(0, 0, 0, 0.36), inset 0 1px 0 rgba(255, 255, 255, 0.03);
      --shadow-dock: 0 -10px 32px rgba(0, 0, 0, 0.62);
      --bg-sticky: rgba(22, 27, 34, 0.90);
      --bg-dock: rgba(22, 27, 34, 0.94);

      --you: #10B981;
      --you-bg: rgba(16, 185, 129, 0.13);
      --you-border: rgba(16, 185, 129, 0.34);

      --rival: #FF8C42;
      --rival-bg: rgba(255, 140, 66, 0.13);
      --rival-border: rgba(255, 140, 66, 0.34);

      --warn: #f59e0b;
      --warn-bg: rgba(245, 158, 11, 0.14);
      --danger: #f43f5e;
      --danger-bg: rgba(244, 63, 94, 0.14);
    }

    * { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }
    button, input, select { font-family: inherit; }

    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: var(--border-strong); border-radius: 99px; }

    body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
      background: var(--bg-page);
      color: var(--text-primary);
      line-height: 1.44;
      min-height: 100vh;
      display: flex;
      justify-content: center;
      -webkit-font-smoothing: antialiased;
    }

    .num { font-variant-numeric: tabular-nums; }

    .app-shell {
      width: 100%;
      max-width: 1120px;
      min-height: 100vh;
      background: var(--bg-shell);
      position: relative;
      padding-bottom: 142px;
      border-left: 1px solid var(--border);
      border-right: 1px solid var(--border);
      transition: max-width 0.22s ease;
    }
    body.mobile-view { padding: 10px 0; }
    body.mobile-view .app-shell {
      max-width: 390px;
      min-height: calc(100vh - 20px);
      border-radius: 20px;
      overflow-x: hidden;
      border: 2px solid var(--border-strong);
      box-shadow: 0 20px 55px rgba(0, 0, 0, 0.32);
    }

    /* Compact Dark-to-Burgundy Sports Header */
    .top-header {
      background: var(--header-bg);
      color: #ffffff;
      padding: 8px 16px 9px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    }

    .nav-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 6px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 9px;
    }

    .brand-mark {
      width: 26px;
      height: 26px;
      border-radius: 7px;
      background: var(--brand-red);
      color: #ffffff;
      display: grid;
      place-items: center;
      font-weight: 900;
      font-size: 12px;
      box-shadow: 0 2px 10px rgba(229, 9, 45, 0.40);
    }

    .brand-name {
      font-size: 15.5px;
      font-weight: 800;
      letter-spacing: -0.1px;
      line-height: 1.1;
    }

    .brand-match {
      font-size: 11px;
      color: rgba(255, 255, 255, 0.80);
      font-weight: 500;
    }

    .hdr-btns { display: flex; align-items: center; gap: 6px; }
    .hdr-btn {
      background: rgba(255, 255, 255, 0.14);
      border: 1px solid rgba(255, 255, 255, 0.22);
      color: #ffffff;
      font-size: 11px;
      font-weight: 600;
      padding: 5px 10px;
      border-radius: 99px;
      cursor: pointer;
      backdrop-filter: blur(6px);
      transition: background 0.15s ease, border-color 0.15s ease;
    }
    .hdr-btn:hover { background: rgba(255, 255, 255, 0.24); border-color: rgba(255, 255, 255, 0.36); }

    .score-strip {
      background: rgba(11, 14, 20, 0.56);
      border: 1px solid rgba(255, 255, 255, 0.12);
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06);
      border-radius: 10px;
      padding: 7px 11px;
      backdrop-filter: blur(8px);
      transition: border-color 0.22s ease, box-shadow 0.22s ease;
    }
    .score-strip.fx-wicket { animation: flashWicket 0.7s ease; }
    .score-strip.fx-boundary { animation: flashBoundary 0.65s ease; }

    .score-top {
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 8px;
    }

    .score-main {
      display: flex;
      align-items: baseline;
      gap: 6px;
    }

    .team-code {
      font-size: 10.5px;
      font-weight: 800;
      padding: 1px 6px;
      border-radius: 4px;
      background: var(--csk-bg);
      color: var(--csk-fg);
      align-self: center;
    }

    .runs-big { font-size: 20px; font-weight: 900; letter-spacing: -0.4px; }
    .overs-sm { font-size: 11.5px; color: rgba(255, 255, 255, 0.78); font-weight: 600; }
    .eq-text { font-size: 11.5px; font-weight: 700; color: #fde68a; text-align: right; }

    .crease-row {
      margin-top: 4px;
      padding-top: 4px;
      border-top: 1px solid rgba(255, 255, 255, 0.10);
      display: flex;
      justify-content: space-between;
      gap: 8px;
      font-size: 11px;
      color: rgba(255, 255, 255, 0.88);
      flex-wrap: wrap;
    }

    .over-balls {
      display: flex;
      align-items: center;
      gap: 5px;
      margin-top: 5px;
    }
    .over-lbl { font-size: 10px; color: rgba(255, 255, 255, 0.65); font-weight: 600; margin-right: 2px; }
    .b-pill {
      width: 21px;
      height: 21px;
      border-radius: 50%;
      display: grid;
      place-items: center;
      font-size: 10px;
      font-weight: 700;
      background: rgba(255, 255, 255, 0.16);
      color: #fff;
      border: 1px solid rgba(255, 255, 255, 0.12);
    }
    .b-pill.w { background: #e11d48; border-color: rgba(255,255,255,0.28); box-shadow: 0 2px 6px rgba(225, 29, 72, 0.38); }
    .b-pill.f4 { background: #2563eb; border-color: rgba(255,255,255,0.22); }
    .b-pill.s6 { background: #7c3aed; border-color: rgba(255,255,255,0.22); box-shadow: 0 2px 6px rgba(124, 58, 237, 0.35); }
    .b-pill.ex { background: #0f766e; font-size: 9px; }

    /* Dream11 Tabs */
    .tabs {
      display: grid;
      grid-template-columns: 1fr 1fr 1fr;
      background: var(--bg-sticky);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
      position: sticky;
      top: 0;
      z-index: 30;
    }

    .tab-btn {
      background: transparent;
      border: none;
      border-bottom: 2.5px solid transparent;
      padding: 12px 12px;
      font-size: 13px;
      font-weight: 700;
      color: var(--text-muted);
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: color 0.15s ease, background 0.15s ease, border-color 0.15s ease;
    }
    .tab-btn:hover:not(.active) { color: var(--text-primary); background: var(--bg-sub); }

    .tab-btn.active {
      color: var(--brand-red);
      border-bottom-color: var(--brand-red);
    }

    .tab-count {
      font-size: 10.5px;
      font-weight: 700;
      padding: 1px 6px;
      border-radius: 99px;
      background: var(--bg-sub);
      color: var(--text-secondary);
    }

    .tab-pane { display: none; }
    .tab-pane.active { display: block; }

    /* Responsive Website vs Mobile View Grids */
    .feed {
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    .web-grid-duel, .web-grid-settle {
      display: grid;
      grid-template-columns: 1fr;
      gap: 12px;
    }
    .web-col {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    @media (min-width: 860px) {
      body:not(.mobile-view) .feed { padding: 18px 20px; }
      body:not(.mobile-view) .web-grid-duel { grid-template-columns: 3fr 2fr; gap: 16px; align-items: start; }
      body:not(.mobile-view) .web-grid-settle { grid-template-columns: 3fr 2fr; gap: 16px; align-items: start; }
      body:not(.mobile-view) .web-col { gap: 14px; }
    }

    /* Full Match Scorecard */
    .sc-banner {
      padding: 10px 12px;
      border-radius: 8px;
      background: var(--you-bg);
      border: 1px solid var(--you-border);
      margin-bottom: 10px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 6px;
      font-size: 12.5px;
      font-weight: 700;
    }
    .sc-sub { font-size: 11px; font-weight: 700; color: var(--text-muted); text-transform: uppercase; margin: 10px 0 4px; }
    .sc-tbl { width: 100%; border-collapse: collapse; font-size: 11.5px; }
    .sc-tbl th, .sc-tbl td { padding: 6.5px 5px; border-bottom: 1px solid var(--border); text-align: right; }
    .sc-tbl th:first-child, .sc-tbl td:first-child { text-align: left; }
    .sc-tbl th { font-size: 10px; font-weight: 700; color: var(--text-muted); text-transform: uppercase; background: var(--bg-sub); }
    .sc-tbl tbody tr:hover td { background: var(--bg-sub); }
    .sc-out-desc { display: block; font-size: 10px; color: var(--text-muted); font-weight: 500; }

    .card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 15px;
      box-shadow: var(--shadow-card);
      transition: border-color 0.16s ease, box-shadow 0.16s ease;
    }

    .card-hdr {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 10px;
    }

    .card-title {
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: -0.1px;
      color: var(--text-primary);
    }

    .card-sub {
      font-size: 11px;
      color: var(--text-muted);
      font-weight: 500;
    }

    .btn-outline-sm {
      background: var(--bg-sub);
      border: 1px solid var(--border-strong);
      color: var(--text-primary);
      font-size: 11px;
      font-weight: 600;
      padding: 5px 10px;
      border-radius: 99px;
      cursor: pointer;
      transition: background 0.15s ease, border-color 0.15s ease, transform 0.1s ease;
    }
    .btn-outline-sm:hover { background: var(--bg-hover); border-color: var(--text-muted); }
    .btn-outline-sm:active { transform: translateY(1px); }

    .btn-link {
      background: none;
      border: none;
      color: var(--brand-red);
      font-size: 11.5px;
      font-weight: 600;
      cursor: pointer;
    }

    /* Hero Win Probability */
    .hero-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding-bottom: 10px;
      border-bottom: 1px solid var(--border);
    }

    .win-num {
      font-size: 46px;
      font-weight: 800;
      letter-spacing: -1.8px;
      line-height: 1;
    }
    .win-num.up { color: var(--you); text-shadow: 0 2px 14px rgba(0, 158, 115, 0.16); }
    .win-num.down { color: var(--rival); text-shadow: 0 2px 14px rgba(224, 99, 0, 0.16); }

    .win-caption {
      font-size: 11.5px;
      color: var(--text-secondary);
      font-weight: 500;
      margin-top: 3px;
    }

    .hero-right {
      display: flex;
      flex-direction: column;
      align-items: flex-end;
      gap: 5px;
    }

    .status-tag {
      font-size: 11px;
      font-weight: 700;
      padding: 3px 9px;
      border-radius: 6px;
    }
    .st-comf { background: var(--you-bg); color: var(--you); }
    .st-bal { background: var(--bg-sub); color: var(--text-secondary); }
    .st-tense { background: var(--warn-bg); color: var(--warn); }
    .st-desp { background: var(--danger-bg); color: var(--danger); }

    .swing-pill {
      font-size: 11px;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 6px;
    }
    .swing-pill.up { background: var(--you-bg); color: var(--you); }
    .swing-pill.down { background: var(--rival-bg); color: var(--rival); }

    /* Fan team badges (MI / CSK) */
    .fan-tag {
      font-size: 9.5px;
      font-weight: 800;
      padding: 1px 5px;
      border-radius: 4px;
      letter-spacing: 0.2px;
      display: inline-block;
    }
    .fan-mi { background: var(--mi-bg); color: var(--mi-fg); }
    .fan-csk { background: var(--csk-bg); color: var(--csk-fg); }

    /* Group Leaderboard */
    .group-list {
      margin-top: 10px;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .g-row {
      display: grid;
      grid-template-columns: 22px 1fr auto auto auto;
      align-items: center;
      gap: 8px;
      padding: 8px 10px;
      border-radius: 10px;
      background: var(--bg-sub);
      border: 1px solid var(--border);
      cursor: pointer;
      transition: border-color 0.14s ease, background 0.14s ease;
    }
    .g-row:hover { border-color: var(--border-strong); background: var(--bg-hover); }
    .g-row.focused { border-color: var(--border-strong); background: var(--bg-hover); box-shadow: inset 0 0 0 1px rgba(217, 0, 24, 0.14); }
    .g-rank { font-size: 11.5px; font-weight: 700; color: var(--text-muted); }
    .g-info { display: flex; flex-direction: column; }
    .g-name { font-size: 12.5px; font-weight: 700; display: flex; align-items: center; gap: 5px; }
    .g-meta { font-size: 10.5px; color: var(--text-muted); }
    .g-prob { font-size: 11.5px; font-weight: 700; color: var(--text-secondary); }
    .g-pts { font-size: 13.5px; font-weight: 800; min-width: 44px; text-align: right; }
    .g-del { background: none; border: none; color: var(--text-muted); font-size: 15px; cursor: pointer; padding: 0 2px; }
    .g-del:hover { color: var(--danger); }

    /* 1v1 Tug-of-War */
    .duel-box {
      margin-top: 10px;
      padding: 11px 12px;
      border-radius: 12px;
      background: var(--bg-sub);
      border: 1px solid var(--border);
    }

    .duel-sides {
      display: grid;
      grid-template-columns: 1fr auto 1fr;
      align-items: center;
      gap: 8px;
    }

    .side-col.right { text-align: right; }
    .side-head { font-size: 12px; font-weight: 700; display: flex; align-items: center; gap: 5px; }
    .side-col.right .side-head { justify-content: flex-end; }
    .side-cvc { font-size: 10.5px; color: var(--text-muted); margin-top: 1px; }
    .side-pts { font-size: 20px; font-weight: 800; margin-top: 2px; }

    .lead-chip {
      font-size: 10.5px;
      font-weight: 800;
      padding: 3.5px 10px;
      border-radius: 99px;
      background: var(--bg-card);
      border: 1px solid var(--border);
      color: var(--text-secondary);
      white-space: nowrap;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
    }
    .lead-chip.you { color: var(--you); border-color: var(--you-border); background: var(--you-bg); }
    .lead-chip.rival { color: var(--rival); border-color: var(--rival-border); background: var(--rival-bg); }

    .tug-bar {
      height: 8px;
      border-radius: 99px;
      background: var(--border);
      overflow: hidden;
      display: flex;
      margin-top: 9px;
      position: relative;
      box-shadow: inset 0 1px 2px rgba(0,0,0,0.12);
    }
    .tug-left { height: 100%; background: var(--you); transition: width 0.25s ease; }
    .tug-right { height: 100%; flex: 1; background: var(--rival); }
    .tug-mid { position: absolute; left: 50%; top: 0; bottom: 0; width: 1.5px; background: var(--bg-card); }

    .last-ball-line {
      margin-top: 9px;
      font-size: 12px;
      color: var(--text-secondary);
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
    }

    .chart-wrap {
      position: relative;
      margin-top: 10px;
      padding: 10px 8px 3px;
      border-radius: 10px;
      background: var(--bg-sub);
      border: 1px solid var(--border);
    }
    .chart-svg { width: 100%; height: 104px; display: block; cursor: crosshair; touch-action: none; }
    .chart-axis { display: flex; justify-content: space-between; font-size: 10px; color: var(--text-muted); padding: 2px 4px 2px; }
    .chart-tooltip {
      position: absolute;
      top: 8px;
      left: 50%;
      transform: translateX(-50%);
      background: var(--bg-card);
      border: 1px solid var(--border-strong);
      border-radius: 7px;
      padding: 4px 8px;
      font-size: 10.5px;
      font-weight: 600;
      color: var(--text-primary);
      box-shadow: 0 6px 18px rgba(0, 0, 0, 0.35);
      pointer-events: none;
      white-space: nowrap;
      z-index: 10;
    }
    @keyframes flashWicket {
      0% { border-color: rgba(229, 9, 45, 0.85); box-shadow: 0 0 0 3px rgba(229, 9, 45, 0.25); }
      100% { border-color: rgba(255, 255, 255, 0.12); box-shadow: none; }
    }
    @keyframes flashBoundary {
      0% { border-color: rgba(16, 185, 129, 0.85); box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.22); }
      100% { border-color: rgba(255, 255, 255, 0.12); box-shadow: none; }
    }
    @keyframes popMetric {
      0% { transform: scale(1); }
      45% { transform: scale(1.08); }
      100% { transform: scale(1); }
    }
    .fx-pop { animation: popMetric 0.36s ease; }

    .hero-btns {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      margin-top: 10px;
    }

    .btn-primary {
      background: linear-gradient(180deg, #e6001a 0%, #c70016 100%);
      color: #ffffff;
      border: 1px solid rgba(255, 255, 255, 0.14);
      border-radius: 9px;
      padding: 9.5px 12px;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      box-shadow: 0 2px 8px rgba(217, 0, 24, 0.24);
      transition: filter 0.15s ease, transform 0.1s ease, box-shadow 0.15s ease;
    }
    .btn-primary:hover { filter: brightness(1.06); box-shadow: 0 4px 12px rgba(217, 0, 24, 0.30); }
    .btn-primary:active { transform: translateY(1px); }

    .btn-secondary {
      background: var(--bg-sub);
      color: var(--text-primary);
      border: 1px solid var(--border-strong);
      border-radius: 9px;
      padding: 9.5px 12px;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      transition: background 0.15s ease, border-color 0.15s ease, transform 0.1s ease;
    }
    .btn-secondary:hover { background: var(--bg-hover); border-color: var(--text-muted); }
    .btn-secondary:active { transform: translateY(1px); }

    .recap-box {
      margin-top: 10px;
      padding: 10px 12px;
      border-radius: 8px;
      background: var(--bg-sub);
      border-left: 3px solid var(--you);
      font-size: 12.5px;
      color: var(--text-primary);
    }
    .recap-meta { font-size: 10.5px; font-weight: 700; color: var(--text-muted); margin-bottom: 3px; }

    /* Cheer-For */
    .cheer-matchup {
      font-size: 12px;
      color: var(--text-secondary);
      margin-bottom: 9px;
      display: flex;
      justify-content: space-between;
    }

    .cheer-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 8px; }
    .cheer-tile { padding: 8px 10px; border-radius: 8px; border: 1px solid; }
    .cheer-tile.you { background: var(--you-bg); border-color: var(--you-border); }
    .cheer-tile.rival { background: var(--rival-bg); border-color: var(--rival-border); }
    .ct-lbl { font-size: 10px; font-weight: 700; color: var(--text-secondary); text-transform: uppercase; }
    .ct-val { font-size: 13.5px; font-weight: 800; margin-top: 1px; }
    .cheer-tile.you .ct-val { color: var(--you); }
    .cheer-tile.rival .ct-val { color: var(--rival); }
    .ct-sub { font-size: 10.5px; color: var(--text-secondary); }

    .outcomes-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; }
    .oc-cell { background: var(--bg-sub); border-radius: 8px; padding: 6.5px 4px; text-align: center; border: 1px solid var(--border); transition: border-color 0.15s ease; }
    .oc-cell.best-y { background: var(--you-bg); border-color: var(--you-border); }
    .oc-cell.best-r { background: var(--rival-bg); border-color: var(--rival-border); }
    .oc-k { font-size: 10px; font-weight: 700; color: var(--text-muted); }
    .oc-v { font-size: 11.5px; font-weight: 800; margin-top: 1px; }

    /* Turning Points */
    .tp-list { display: flex; flex-direction: column; gap: 6px; }
    .tp-row {
      display: grid;
      grid-template-columns: 46px 1fr auto;
      align-items: center;
      gap: 9px;
      padding: 8.5px 10px;
      border-radius: 10px;
      background: var(--bg-sub);
      cursor: pointer;
      border: 1px solid var(--border);
      transition: border-color 0.15s ease, background 0.15s ease, transform 0.1s ease;
    }
    .tp-row:hover { border-color: var(--border-strong); background: var(--bg-hover); }
    .tp-row.cur { border-color: var(--brand-red); box-shadow: inset 0 0 0 1px rgba(217, 0, 24, 0.18); }
    .tp-ov { font-size: 11.5px; font-weight: 800; color: var(--text-primary); }
    .tp-txt { font-size: 12px; font-weight: 600; color: var(--text-primary); }
    .tp-sub { font-size: 10.5px; color: var(--text-muted); }
    .tp-delta { font-size: 12px; font-weight: 800; }

    /* Differentials */
    .rival-pills { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 8px; }
    .r-pill { font-size: 11px; font-weight: 600; padding: 4px 10px; border-radius: 99px; background: var(--bg-sub); color: var(--text-secondary); border: 1px solid var(--border); cursor: pointer; transition: background 0.14s ease, color 0.14s ease, border-color 0.14s ease; }
    .r-pill:hover:not(.active) { border-color: var(--border-strong); color: var(--text-primary); }
    .r-pill.active { background: var(--text-primary); color: var(--bg-card); border-color: var(--text-primary); }

    .diff-cols { display: grid; grid-template-columns: 1.5fr 0.9fr 0.6fr 0.85fr; gap: 6px; font-size: 10px; font-weight: 700; color: var(--text-muted); padding: 0 6px 5px; text-transform: uppercase; }
    .diff-cols span:nth-child(n+2) { text-align: right; }
    .diff-rows { display: flex; flex-direction: column; gap: 4px; }
    .diff-r { display: grid; grid-template-columns: 1.5fr 0.9fr 0.6fr 0.85fr; align-items: center; gap: 6px; padding: 7px 6px; border-bottom: 1px solid var(--border); font-size: 12px; }
    .diff-r:last-child { border-bottom: none; }
    .diff-r.shared { opacity: 0.55; }
    .diff-name { font-weight: 600; }
    .diff-role { font-size: 10px; color: var(--text-muted); margin-left: 4px; }
    .diff-mult { text-align: right; font-size: 11px; color: var(--text-secondary); }
    .diff-raw { text-align: right; color: var(--text-secondary); }
    .diff-net { text-align: right; font-weight: 700; }

    /* Group Chat & Banter */
    .banter-list { display: flex; flex-direction: column; gap: 6px; max-height: 225px; overflow-y: auto; margin-bottom: 9px; padding-right: 2px; }
    .b-msg { padding: 8px 10px; border-radius: 10px; background: var(--bg-sub); font-size: 12px; border: 1px solid var(--border); border-left: 3px solid var(--border-strong); }
    .b-msg.you { border-left-color: var(--you); }
    .b-msg.rival { border-left-color: var(--rival); }
    .b-msg.chat-user { background: var(--bg-card); border-color: var(--border-strong); border-left-width: 3px; }
    .b-msg.chat-you { background: var(--you-bg); border-color: var(--you-border); border-left-color: var(--you); }
    .b-meta { font-size: 10px; font-weight: 700; color: var(--text-muted); margin-bottom: 3px; display: flex; justify-content: space-between; align-items: center; gap: 6px; }
    .b-sender-row { display: inline-flex; align-items: center; gap: 5px; color: var(--text-primary); font-weight: 700; }
    .b-dot { width: 7px; height: 7px; border-radius: 50%; display: inline-block; flex-shrink: 0; }
    .b-del { background: none; border: none; color: var(--text-muted); font-size: 13px; line-height: 1; cursor: pointer; padding: 0 2px; opacity: 0.7; }
    .b-del:hover { color: var(--danger); opacity: 1; }

    .chat-composer { display: flex; flex-direction: column; gap: 6px; margin-bottom: 10px; }
    .chat-senders { display: flex; align-items: center; gap: 5px; flex-wrap: wrap; }
    .chat-sender-lbl { font-size: 10.5px; font-weight: 700; color: var(--text-muted); margin-right: 2px; }
    .chat-sender { font-size: 11px; font-weight: 700; padding: 3px 9px; border-radius: 99px; background: var(--bg-sub); color: var(--text-secondary); border: 1px solid var(--border); cursor: pointer; display: inline-flex; align-items: center; gap: 5px; transition: all 0.14s ease; }
    .chat-sender:hover:not(.active) { border-color: var(--border-strong); color: var(--text-primary); }
    .chat-sender.active { background: var(--text-primary); color: var(--bg-card); border-color: var(--text-primary); }
    .chat-quick { display: flex; gap: 5px; flex-wrap: wrap; }
    .chat-rx { font-size: 10.5px; font-weight: 600; padding: 3px 8px; border-radius: 99px; background: var(--bg-sub); color: var(--text-secondary); border: 1px solid var(--border); cursor: pointer; transition: all 0.14s ease; }
    .chat-rx:hover { border-color: var(--border-strong); color: var(--text-primary); background: var(--bg-hover); }
    .chat-form { display: flex; gap: 6px; }
    .chat-input { flex: 1; min-width: 0; padding: 8px 11px; border-radius: 9px; border: 1px solid var(--border-strong); background: var(--bg-sub); color: var(--text-primary); font-size: 12.5px; outline: none; transition: border-color 0.15s ease, box-shadow 0.15s ease; }
    .chat-input:focus { border-color: var(--you); box-shadow: 0 0 0 3px rgba(0, 158, 115, 0.14); }
    .chat-send { padding: 8px 13px; border-radius: 9px; border: none; background: var(--you); color: #ffffff; font-size: 12px; font-weight: 700; cursor: pointer; white-space: nowrap; transition: filter 0.15s ease, transform 0.1s ease; }
    .chat-send:hover { filter: brightness(1.07); }
    .chat-send:active { transform: translateY(1px); }

    .roast-wrap { display: flex; flex-direction: column; gap: 8px; border-top: 1px solid var(--border); padding-top: 9px; }
    .roast-btns { display: flex; gap: 8px; }
    .roast-btns .btn-primary { flex: 1; }
    .roast-card { padding: 10px 12px; border-radius: 9px; background: var(--bg-sub); border: 1px solid var(--border); font-size: 12.5px; font-weight: 500; }
    .roast-foot { display: flex; justify-content: space-between; align-items: center; font-size: 10.5px; color: var(--text-muted); }
    .trace-box { font-size: 10.5px; color: var(--text-muted); background: var(--bg-sub); padding: 8px; border-radius: 6px; font-family: ui-monospace, Menlo, monospace; white-space: pre-wrap; margin-top: 4px; }

    /* Spoiler Shield */
    .shield-row { display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px; }
    .shield-count { font-size: 12px; font-weight: 700; padding: 3px 9px; border-radius: 6px; background: var(--bg-sub); color: var(--text-secondary); }
    .shield-count.warn { background: var(--danger-bg); color: var(--danger); }
    .slider-row { display: flex; align-items: center; gap: 10px; }
    .slider-row input { flex: 1; accent-color: var(--brand-red); cursor: pointer; }
    .shield-foot { margin-top: 7px; font-size: 11.5px; color: var(--text-muted); display: flex; justify-content: space-between; align-items: center; }

    /* Settle It Tab */
    .settle-form { display: flex; gap: 7px; margin-bottom: 9px; }
    .settle-input { flex: 1; padding: 10px 12px; border-radius: 9px; border: 1px solid var(--border-strong); background: var(--bg-sub); color: var(--text-primary); font-size: 13px; outline: none; transition: border-color 0.15s ease, box-shadow 0.15s ease; }
    .settle-input:focus { border-color: var(--brand-red); box-shadow: 0 0 0 3px rgba(217, 0, 24, 0.12); }
    .chip-row { display: flex; gap: 6px; flex-wrap: wrap; }
    .q-chip { font-size: 11px; font-weight: 600; padding: 5px 10px; border-radius: 99px; background: var(--bg-sub); color: var(--text-secondary); border: 1px solid var(--border); cursor: pointer; transition: border-color 0.15s ease, color 0.15s ease, background 0.15s ease; }
    .q-chip:hover { border-color: var(--brand-red); color: var(--text-primary); background: var(--bg-hover); }

    .verdict-list { display: flex; flex-direction: column; gap: 10px; }
    .verdict-item { padding: 11px 12px; border-radius: 10px; background: var(--bg-sub); border: 1px solid var(--border); }
    .v-q { font-size: 11px; font-weight: 700; color: var(--text-muted); margin-bottom: 4px; }
    .v-ans { font-size: 13px; font-weight: 600; color: var(--text-primary); }
    .v-bars { margin-top: 9px; display: flex; flex-direction: column; gap: 6px; }
    .v-bar-row { display: grid; grid-template-columns: 96px 1fr 46px; align-items: center; gap: 8px; font-size: 11.5px; font-weight: 600; }
    .v-track { height: 8px; border-radius: 99px; background: var(--border); overflow: hidden; }
    .v-fill { height: 100%; border-radius: 99px; }

    .ledger-tbl { width: 100%; border-collapse: collapse; font-size: 11px; margin-top: 8px; }
    .ledger-tbl th, .ledger-tbl td { padding: 6px 4px; border-bottom: 1px solid var(--border); text-align: left; }
    .ledger-tbl th { font-size: 10px; color: var(--text-muted); font-weight: 700; text-transform: uppercase; }

    /* How It Works Grid (Image 2 style) */
    .how-grid {
      display: grid;
      grid-template-columns: 1fr;
      gap: 12px;
      padding: 14px 12px;
    }
    @media (min-width: 720px) {
      .how-grid { grid-template-columns: repeat(3, 1fr); gap: 14px; padding: 18px 16px; }
    }
    .how-card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px;
      box-shadow: var(--shadow-card);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 14px;
      transition: border-color 0.16s ease, transform 0.16s ease;
    }
    .how-card:hover { border-color: var(--border-strong); transform: translateY(-1px); }
    .how-eyebrow {
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.7px;
      text-transform: uppercase;
      color: var(--brand-red);
      margin-bottom: 6px;
    }
    .how-title {
      font-size: 16px;
      font-weight: 800;
      color: var(--text-primary);
      margin-bottom: 7px;
      line-height: 1.25;
    }
    .how-body {
      font-size: 12.5px;
      color: var(--text-secondary);
      line-height: 1.55;
    }
    .how-pill {
      align-self: flex-start;
      font-size: 10px;
      font-weight: 800;
      letter-spacing: 0.5px;
      text-transform: uppercase;
      padding: 5px 10px;
      border-radius: 7px;
    }
    .how-pill.red {
      background: rgba(217, 0, 24, 0.12);
      color: #f04458;
      border: 1px solid rgba(217, 0, 24, 0.28);
    }
    .how-pill.amber {
      background: var(--warn-bg);
      color: var(--warn);
      border: 1px solid rgba(200, 112, 0, 0.30);
    }
    :root:not([data-theme="dark"]) .how-pill.red { color: #b80015; }
    @media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .how-pill.red { color: #ff6b7c; } }

    /* Bottom Replay & Over Navigator Dock (Image 1 style) */
    .dock {
      position: fixed;
      bottom: 0;
      left: 50%;
      transform: translateX(-50%);
      width: 100%;
      max-width: 1120px;
      background: var(--bg-dock);
      backdrop-filter: blur(14px);
      border-top: 1px solid var(--border);
      border-left: 1px solid var(--border);
      border-right: 1px solid var(--border);
      box-shadow: var(--shadow-dock);
      padding: 10px 18px calc(10px + env(safe-area-inset-bottom, 0px));
      z-index: 40;
      transition: max-width 0.22s ease;
    }
    body.mobile-view .dock {
      max-width: 390px;
      bottom: 10px;
      border-radius: 0 0 18px 18px;
      padding: 8px 10px calc(8px + env(safe-area-inset-bottom, 0px));
    }
    body.mobile-view .how-grid { grid-template-columns: 1fr !important; padding: 12px !important; }
    body.mobile-view .dock-grp { gap: 4px; }
    body.mobile-view .d-btn { height: 31px; padding: 0 8px; font-size: 11px; }
    body.mobile-view .d-btn.play { padding: 0 11px; }
    body.mobile-view .d-btn.spd { height: 28px; padding: 0 6px; font-size: 10.5px; }
    body.mobile-view .d-btn.jump { height: 28px; padding: 0 7px; font-size: 10.5px; }

    .dock-btns {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 6px;
      margin-bottom: 6px;
    }
    .dock-grp { display: flex; align-items: center; gap: 5px; }
    .d-btn {
      background: var(--bg-sub);
      color: var(--text-primary);
      border: 1px solid var(--border-strong);
      border-radius: 99px;
      height: 34px;
      padding: 0 11px;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      white-space: nowrap;
      transition: background 0.14s ease, border-color 0.14s ease, transform 0.1s ease;
    }
    .d-btn:active { transform: translateY(1px); }
    @media (max-width: 480px) {
      .dock { padding: 8px 10px calc(8px + env(safe-area-inset-bottom, 0px)); }
      .dock-grp { gap: 4px; }
      .d-btn { height: 31px; padding: 0 8px; font-size: 11px; }
      .d-btn.play { padding: 0 11px; }
      .d-btn.spd { height: 28px; padding: 0 6px; font-size: 10.5px; }
      .d-btn.jump { height: 28px; padding: 0 7px; font-size: 10.5px; }
      .tab-btn { font-size: 12px; padding: 10px 6px; }
    }
    .d-btn:hover { background: var(--bg-hover); }
    .d-btn svg { width: 13px; height: 13px; fill: currentColor; flex-shrink: 0; }
    .d-btn.play {
      background: #14e3a8;
      color: #072219;
      border-color: #14e3a8;
      padding: 0 15px;
      font-weight: 800;
      box-shadow: 0 3px 14px rgba(20, 227, 168, 0.30);
    }
    .d-btn.play:hover { filter: brightness(1.05); }
    .d-btn.spd { border-radius: 8px; padding: 0 8px; height: 30px; font-size: 11px; }
    .d-btn.spd.on { background: var(--text-primary); color: var(--bg-card); border-color: var(--text-primary); }
    .d-btn.jump { border-radius: 8px; height: 30px; padding: 0 9px; font-size: 11px; background: var(--csk-bg); color: var(--csk-fg); border-color: #e2b800; }

    .over-nav-wrap { display: flex; flex-direction: column; gap: 2px; }
    .over-range {
      -webkit-appearance: none;
      appearance: none;
      width: 100%;
      height: 24px;
      background: transparent;
      outline: none;
      cursor: pointer;
      touch-action: pan-y;
    }
    .over-range::-webkit-slider-runnable-track {
      height: 6px;
      border-radius: 99px;
      background: linear-gradient(90deg, #14e3a8 var(--pct, 0%), var(--border-strong) var(--pct, 0%));
    }
    .over-range::-webkit-slider-thumb {
      -webkit-appearance: none;
      appearance: none;
      width: 18px;
      height: 18px;
      margin-top: -6px;
      border-radius: 50%;
      background: #0e1726;
      border: 3px solid #14e3a8;
      box-shadow: 0 0 0 4px rgba(20, 227, 168, 0.22);
      cursor: pointer;
    }
    .over-range::-moz-range-track {
      height: 6px;
      border-radius: 99px;
      background: linear-gradient(90deg, #14e3a8 var(--pct, 0%), var(--border-strong) var(--pct, 0%));
    }
    .over-range::-moz-range-thumb {
      width: 18px;
      height: 18px;
      border-radius: 50%;
      background: #0e1726;
      border: 3px solid #14e3a8;
      box-shadow: 0 0 0 4px rgba(20, 227, 168, 0.22);
      cursor: pointer;
    }
    .over-ticks {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 10.5px;
      font-weight: 600;
      color: var(--text-muted);
    }
    .ov-tick {
      background: none;
      border: none;
      color: var(--text-muted);
      font-size: 10.5px;
      font-weight: 700;
      cursor: pointer;
      padding: 1px 4px;
      border-radius: 4px;
    }
    .ov-tick:hover, .ov-tick.active { color: #14e3a8; }
    .dock-cnt { font-size: 10.5px; font-weight: 700; color: var(--text-secondary); }

    /* Modals */
    .backdrop { position: fixed; inset: 0; background: rgba(0, 0, 0, 0.58); backdrop-filter: blur(4px); display: none; align-items: center; justify-content: center; padding: 16px; z-index: 100; }
    .backdrop.open { display: flex; }
    .modal { width: 100%; max-width: 420px; max-height: 86vh; overflow-y: auto; background: var(--bg-card); border: 1px solid var(--border-strong); border-radius: 14px; padding: 18px; box-shadow: 0 24px 64px rgba(0, 0, 0, 0.36); }
    .modal h3 { font-size: 15.5px; font-weight: 800; margin-bottom: 8px; }
    .modal p, .modal li { font-size: 12.5px; color: var(--text-secondary); line-height: 1.5; }
    .modal ul { margin: 8px 0 8px 18px; }
    .m-input, .m-select { width: 100%; margin-top: 5px; padding: 8px 10px; border-radius: 8px; border: 1px solid var(--border-strong); background: var(--bg-sub); color: var(--text-primary); font-size: 12.5px; outline: none; }
    .m-input:focus, .m-select:focus { border-color: var(--brand-red); box-shadow: 0 0 0 3px rgba(217, 0, 24, 0.12); }
    .m-actions { display: flex; justify-content: flex-end; gap: 8px; margin-top: 14px; }
    .preset-row { display: flex; gap: 6px; flex-wrap: wrap; margin: 8px 0; }
    .preset-b { font-size: 11px; font-weight: 600; padding: 5px 9px; border-radius: 6px; background: var(--bg-sub); color: var(--text-primary); border: 1px solid var(--border); cursor: pointer; }
    .preset-b.active { border-color: var(--brand-red); color: var(--brand-red); }
    .xi-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 5px; margin-top: 8px; }
    .xi-item { display: flex; align-items: center; gap: 6px; padding: 5px 7px; border-radius: 6px; background: var(--bg-sub); font-size: 11.5px; cursor: pointer; }
    .xi-item input { accent-color: var(--brand-red); }
  </style>
</head>
<body>
  <div class="app-shell" id="appShell">
    <header class="top-header">
      <div class="nav-row">
        <div class="brand">
          <div class="brand-mark" style="width:30px;font-size:12px;">HK</div>
          <div>
            <div class="brand-name">Hisaab Kitaaab</div>
            <div class="brand-match" id="hdrSub">MI vs CSK · IPL 2019 Final</div>
          </div>
        </div>
        <div class="hdr-btns">
          <button class="hdr-btn" id="btnViewMode">Mobile View</button>
          <button class="hdr-btn" id="btnTheme">Light</button>
        </div>
      </div>

      <div class="score-strip">
        <div class="score-top">
          <div class="score-main">
            <span class="team-code">CSK</span>
            <span class="runs-big num" id="hdrScore">0/0</span>
            <span class="overs-sm num" id="hdrOvers">(0.0 ov)</span>
          </div>
          <div class="eq-text num" id="hdrNeed">MI 149/8 · Target 150 · Need 150 off 120</div>
        </div>
        <div class="crease-row">
          <div id="hdrBatters">🏏 <strong>du Plessis*</strong> 0(0) · Watson 0(0)</div>
          <div id="hdrBowler">⚾ McClenaghan 0/0</div>
        </div>
        <div class="over-balls" id="hdrThisOver">
          <span class="over-lbl">This over</span>
        </div>
      </div>
    </header>

    <div class="tabs">
      <button class="tab-btn active" data-tab="duel">Replay Duel</button>
      <button class="tab-btn" data-tab="settle">Settle It</button>
      <button class="tab-btn" data-tab="how">How It Works</button>
    </div>

    <!-- TAB 1: LIVE DUEL -->
    <div class="tab-pane active" id="pane-duel">
      <main class="feed">
        <div class="web-grid-duel">
          <div class="web-col">
            <!-- Hero Win Chance & Group Standings -->
            <section class="card">
              <div class="card-hdr">
                <div>
                  <div class="card-title" id="heroCardTitle">Your Win Chance</div>
                  <div class="card-sub" id="winEyebrow">Chance to beat Parth from this ball</div>
                </div>
                <div style="display:flex;gap:6px;">
                  <button class="btn-outline-sm" id="btnToggleScorecard">Scorecard</button>
                  <button class="btn-outline-sm" id="btnOpenAddFriend">+ Add Friend</button>
                </div>
              </div>

              <div class="hero-top">
                <div>
                  <div class="win-num num" id="winPct">--%</div>
                  <div class="win-caption num" id="h2hSubLine" style="display:none;"></div>
                </div>
                <div class="hero-right">
                  <span class="status-tag st-comf num" id="pressureBadge">RRR 7.50 · Comfortable</span>
                  <span id="swingBadgeWrap"></span>
                </div>
              </div>

              <div class="group-list" id="groupBoard" style="display:none;"></div>

              <div class="duel-box">
                <div class="duel-sides">
                  <div class="side-col">
                    <div class="side-head">YOU <span class="fan-tag fan-mi" id="youFanBadge">MI</span></div>
                    <div class="side-cvc" id="youCvcTag">C: Bumrah · VC: Malinga</div>
                    <div class="side-pts num" id="youPts" style="color:var(--you);">0.0</div>
                  </div>
                  <div class="lead-chip num" id="duelLeadPill">TIED</div>
                  <div class="side-col right">
                    <div class="side-head"><span class="fan-tag fan-csk" id="rivalFanBadge">CSK</span> <span id="rivalNameLabel">Parth</span></div>
                    <div class="side-cvc" id="rivalCvcTag">C: Watson · VC: du Plessis</div>
                    <div class="side-pts num" id="rivalPts" style="color:var(--rival);">0.0</div>
                  </div>
                </div>
                <div class="tug-bar">
                  <div class="tug-left" id="tugYou" style="width:50%;"></div>
                  <div class="tug-mid"></div>
                  <div class="tug-right" id="tugRival"></div>
                </div>
              </div>

              <div class="last-ball-line" id="lastBallBanner">
                <span>Ready to start chase</span>
                <span class="card-sub num">0/120</span>
              </div>

              <div class="chart-wrap">
                <div class="chart-tooltip" id="chartTooltip" style="display:none;"></div>
                <svg class="chart-svg" id="probChart" viewBox="0 0 440 104" preserveAspectRatio="none"></svg>
                <div class="chart-axis">
                  <span>0 ov</span>
                  <span>Hover played balls · Tap anywhere to jump</span>
                  <span>20 ov</span>
                </div>
              </div>

              <div class="hero-btns">
                <button class="btn-primary" id="btnHeroLastOver">Jump to Last Over</button>
                <button class="btn-secondary" id="btnCatchMeUp">Catch Me Up</button>
              </div>
              <div class="recap-box" id="recapPanel" style="display:none;"></div>
            </section>

            <!-- Cheer-For Tip -->
            <section class="card">
              <div class="card-hdr">
                <div class="card-title">What to Root For</div>
                <div class="card-sub" id="cheerVsTag">vs Parth</div>
              </div>
              <div class="cheer-matchup" id="cheerMatchup">
                <span>Next: <strong>McClenaghan</strong> to <strong>du Plessis</strong></span>
                <span class="num">0.1</span>
              </div>
              <div id="cheerContent"></div>
            </section>

            <!-- Full Match Scorecard (auto-opens at ball 120 or toggled anytime) -->
            <section class="card" id="scorecardCard" style="display:none;">
              <div class="card-hdr">
                <div class="card-title">Full Match Scorecard</div>
                <button class="btn-link" id="btnHideScorecard">Hide</button>
              </div>
              <div id="scorecardBody"></div>
            </section>
          </div>

          <div class="web-col">
            <!-- Turning Points -->
            <section class="card">
              <div class="card-hdr" style="margin-bottom:0;">
                <div>
                  <div class="card-title">Turning Points</div>
                  <div class="card-sub" id="timelineTag">Biggest 3 swings</div>
                </div>
                <button class="btn-link" id="btnToggleTimeline">Show</button>
              </div>
              <div id="timelineBody" style="display:none;margin-top:10px;">
                <div class="tp-list" id="timelineList"></div>
              </div>
            </section>

            <!-- Differentials -->
            <section class="card">
              <div class="card-hdr" style="margin-bottom:0;">
                <div class="card-title">Who Decides It</div>
                <div style="display:flex;align-items:center;gap:10px;">
                  <button class="btn-link" id="btnToggleShared" style="display:none;">Show 4 shared</button>
                  <button class="btn-link" id="btnToggleDiff">Show</button>
                </div>
              </div>
              <div id="diffBody" style="display:none;margin-top:10px;">
                <div class="rival-pills" id="rivalSwitcher" style="display:none;"></div>
                <div class="diff-cols">
                  <span>Player</span>
                  <span id="diffMultHdr">You / Parth</span>
                  <span>Pts</span>
                  <span>Net</span>
                </div>
                <div class="diff-rows" id="diffList"></div>
              </div>
            </section>

            <!-- Group Chat, Banter & Optional AI Roast -->
            <section class="card">
              <div class="card-hdr" style="margin-bottom:0;">
                <div>
                  <div class="card-title">Group Chat</div>
                  <div class="card-sub">Chat with friends · live reactions</div>
                </div>
                <div style="display:flex;align-items:center;gap:10px;">
                  <button class="btn-link" id="btnClearChat" style="display:none;">Clear</button>
                  <button class="btn-link" id="btnToggleChat">Show</button>
                </div>
              </div>
              <div id="chatBody" style="display:none;margin-top:10px;">
                <div class="banter-list" id="banterFeed"></div>
                <div class="chat-composer">
                  <div class="chat-quick" id="chatQuickRow">
                    <button type="button" class="chat-rx" data-rx="🔥 Kya ball hai!">🔥 Kya ball hai!</button>
                    <button type="button" class="chat-rx" data-rx="😂 Gaya boss!">😂 Gaya boss!</button>
                    <button type="button" class="chat-rx" data-rx="💙 MI jeetega!">💙 MI jeetega!</button>
                    <button type="button" class="chat-rx" data-rx="💛 Whistle Podu!">💛 Whistle Podu!</button>
                  </div>
                  <form class="chat-form" id="chatForm">
                    <input class="chat-input" id="chatInput" type="text" maxlength="220" placeholder="Message the group..." autocomplete="off" />
                    <button type="submit" class="chat-send" id="btnSendChat">Send</button>
                  </form>
                </div>
                <div class="roast-wrap">
                  <div class="roast-btns">
                    <button class="btn-primary" id="btnRoast">🔥 Roast Parth</button>
                    <button class="btn-secondary" id="btnCopyRoast" style="display:none;">📋 Copy</button>
                  </div>
                  <div class="roast-card" id="roastOutput" style="display:none;"></div>
                  <div class="roast-foot">
                    <span id="roastStatusText">Optional AI roast (group chat above works without it)</span>
                  </div>
                </div>
              </div>
            </section>

            <!-- Spoiler Shield -->
            <section class="card">
              <div class="card-hdr" style="margin-bottom:0;">
                <div class="card-title">Spoiler Shield</div>
                <div style="display:flex;align-items:center;gap:10px;">
                  <span class="shield-count num" id="shieldBadge">🛡️ 0 held</span>
                  <button class="btn-link" id="btnToggleShield">Show</button>
                </div>
              </div>
              <div id="shieldBody" style="display:none;margin-top:10px;">
                <div class="slider-row">
                  <input type="range" id="lagSlider" min="0" max="60" step="4" value="20" />
                  <span class="card-sub num" id="lagVal" style="min-width:74px;text-align:right;font-weight:700;color:var(--text-primary);">20s (5 balls)</span>
                </div>
                <div class="shield-foot" id="shieldNote">
                  <span>Holding alerts 20s ahead of your stream</span>
                  <button class="btn-link" id="btnPeekSpoilers">Peek</button>
                </div>
                <div id="spoilerPeek" style="display:none;margin-top:6px;font-size:11px;color:var(--text-secondary);"></div>
              </div>
            </section>
          </div>
        </div>
      </main>
    </div>

    <!-- TAB 2: SETTLE IT -->
    <div class="tab-pane" id="pane-settle">
      <main class="feed">
        <div class="web-grid-settle">
          <div class="web-col">
            <section class="card">
              <div class="card-hdr">
                <div>
                  <div class="card-title">Settle a Debate</div>
                  <div class="card-sub" id="settleContextLine">At 0.0 ov · CSK 0/0 · YOU vs Parth</div>
                </div>
              </div>
              <form class="settle-form" id="settleForm">
                <input type="text" class="settle-input" id="settleInput" placeholder="Ask about captains, Bumrah's dots, death overs..." />
                <button type="submit" class="btn-primary">Ask</button>
              </form>
              <div class="chip-row">
                <button type="button" class="q-chip" data-q="Whose captain paid off more?">Whose captain paid off more?</button>
                <button type="button" class="q-chip" data-q="Compare everyone's total points">Compare everyone</button>
                <button type="button" class="q-chip" data-q="How many points did Bumrah's dots give?">Bumrah's dots</button>
                <button type="button" class="q-chip" data-q="Who won the death overs (16-20)?">Death overs (16-20)</button>
              </div>
            </section>

            <section class="card">
              <div class="card-hdr">
                <div class="card-title">Answer</div>
                <button class="btn-link" id="btnClearSettle" style="display:none;">Clear</button>
              </div>
              <div class="verdict-list" id="settleHistory">
                <div class="card-sub">Pick a question above or type your own to settle it with exact match numbers.</div>
              </div>
            </section>
          </div>

          <div class="web-col">
            <section class="card">
              <div class="card-hdr">
                <div class="card-title">Ball-by-Ball Ledger</div>
                <button class="btn-link" id="btnToggleLedger">Show recent</button>
              </div>
              <div class="card-sub">Exact delivery log queried when answering questions.</div>
              <div id="ledgerWrap" style="display:none;overflow-x:auto;"></div>
            </section>
          </div>
        </div>
      </main>
    </div>

    <!-- TAB 3: HOW IT WORKS (6-Card Architecture Overview) -->
    <div class="tab-pane" id="pane-how">
      <div class="how-grid">
        <article class="how-card">
          <div>
            <div class="how-eyebrow">01 / THE MATCH</div>
            <h3 class="how-title">Turn a locked team into a live duel</h3>
            <p class="how-body">Shared picks cancel out. Hisaab Kitaaab surfaces only the differentials, then shows the fantasy points and the simulated chance you finish ahead of Parth or your group.</p>
          </div>
          <span class="how-pill red">✓ WORKING PROTOTYPE</span>
        </article>

        <article class="how-card">
          <div>
            <div class="how-eyebrow">02 / THE MODEL</div>
            <h3 class="how-title">Estimate the endings, ball by ball</h3>
            <p class="how-body">A multinomial logistic regression learned seven delivery outcomes from 76,498 pre-2019 Cricsheet IPL chase balls. Held-out 2019+ evaluation log loss is 1.4766 versus a 1.5135 frequency baseline. The 2019 final replay itself was excluded.</p>
          </div>
          <span class="how-pill red">✓ TRAINED MODEL · 500 SIMULATIONS</span>
        </article>

        <article class="how-card">
          <div>
            <div class="how-eyebrow">03 / THE AGENT</div>
            <h3 class="how-title">Give the group chat a little intelligence</h3>
            <p class="how-body">The tool-use agent reads duel state, swing, and player differentials, then chooses a short roast, consolation, or silence. With a local API key, Claude explains checked match state and team picks; the rule-based fallback works offline without it.</p>
          </div>
          <span class="how-pill amber">RULE FALLBACK · LLM KEY OPTIONAL</span>
        </article>

        <article class="how-card">
          <div>
            <div class="how-eyebrow">04 / THE RECEIPT</div>
            <h3 class="how-title">Ask it. See the numbers.</h3>
            <p class="how-body">Settle It maps questions to a structured JSON query and runs it deterministically against the 120-ball replay table. Claude can map varied wording when configured; app code calculates every total.</p>
          </div>
          <span class="how-pill amber">QUERY FALLBACK · LLM KEY OPTIONAL</span>
        </article>

        <article class="how-card">
          <div>
            <div class="how-eyebrow">05 / THE SPOILER</div>
            <h3 class="how-title">Watch on your own clock</h3>
            <p class="how-body">Pick a stream lag in seconds. Spoiler Shield counts the boundaries and wickets your ahead-of-you group chat has already seen while your stream catches up.</p>
          </div>
          <span class="how-pill red">✓ WORKING PROTOTYPE</span>
        </article>

        <article class="how-card">
          <div>
            <div class="how-eyebrow">06 / THE HONEST BIT</div>
            <h3 class="how-title">What this demo can't claim</h3>
            <p class="how-body">Both the probability model and the 120-ball IPL 2019 Final replay (148/7) use real Cricsheet deliveries (with wides/no-balls folded onto legal balls). Sample fantasy teams and simplified scoring rules are used with no live match feed.</p>
          </div>
          <span class="how-pill amber">LIMITATIONS SHOWN IN PRODUCT</span>
        </article>
      </div>
    </div>
  </div>

  <!-- Bottom Over Navigator & Replay Bar -->
  <div class="dock" id="replayDock">
    <div class="dock-btns">
      <div class="dock-grp">
        <button class="d-btn" id="btnPrev" title="Previous ball">
          <svg viewBox="0 0 24 24"><path d="M6 6h2v12H6zm3.5 6 8.5 6V6z"/></svg>
          <span>Prev</span>
        </button>
        <button class="d-btn play" id="btnPlay" title="Play or Pause">
          <svg id="playIcon" viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
          <span id="playLabel">Play</span>
        </button>
        <button class="d-btn" id="btnNext" title="Next ball">
          <span>Next</span>
          <svg viewBox="0 0 24 24"><path d="M16 6h2v12h-2zm-10 12 8.5-6L6 6z"/></svg>
        </button>
      </div>
      <div class="dock-grp">
        <button class="d-btn spd" id="btnPrevOv" title="Previous over">-1 Ov</button>
        <button class="d-btn spd" id="btnNextOv" title="Next over">+1 Ov</button>
        <button class="d-btn spd on" data-speed="1">1x</button>
        <button class="d-btn spd" data-speed="2">2x</button>
        <button class="d-btn spd" data-speed="4">4x</button>
        <button class="d-btn jump" id="btnLastOver">20th Ov</button>
      </div>
    </div>
    <div class="over-nav-wrap">
      <input type="range" class="over-range" id="ballSlider" min="0" max="120" value="0" style="--pct:0%;" />
      <div class="over-ticks">
        <button type="button" class="ov-tick num active" data-over-ball="0">0</button>
        <button type="button" class="ov-tick num" data-over-ball="30">5</button>
        <button type="button" class="ov-tick num" data-over-ball="60">10</button>
        <button type="button" class="ov-tick num" data-over-ball="90">15</button>
        <span class="dock-cnt num" id="dockBallCounter">0.0 ov · 0/120</span>
        <button type="button" class="ov-tick num" data-over-ball="120">20 ov</button>
      </div>
    </div>
  </div>

  <!-- Add Friend Modal -->
  <div class="backdrop" id="addFriendModal">
    <div class="modal">
      <h3>Add Friend to League</h3>
      <div style="display:grid;grid-template-columns:1.4fr 1fr;gap:8px;">
        <div>
          <label style="font-size:11.5px;font-weight:700;">Name</label>
          <input type="text" class="m-input" id="afNameInput" placeholder="e.g. Priya, Arjun" maxlength="16" />
        </div>
        <div>
          <label style="font-size:11.5px;font-weight:700;">Supports</label>
          <select class="m-select" id="afTeamSelect">
            <option value="CSK">CSK</option>
            <option value="MI">MI</option>
          </select>
        </div>
      </div>

      <div style="font-size:11.5px;font-weight:700;margin-top:10px;">Quick Preset</div>
      <div class="preset-row" id="afPresetRow">
        <button type="button" class="preset-b active" data-preset="csk_finishers">Priya (CSK)</button>
        <button type="button" class="preset-b" data-preset="mi_bowlers">Arjun (MI)</button>
        <button type="button" class="preset-b" data-preset="top_order">Kabir (CSK)</button>
      </div>

      <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">
        <div>
          <label style="font-size:11.5px;font-weight:700;">Captain (2x)</label>
          <select class="m-select" id="afCapSelect"></select>
        </div>
        <div>
          <label style="font-size:11.5px;font-weight:700;">Vice-Captain (1.5x)</label>
          <select class="m-select" id="afVcSelect"></select>
        </div>
      </div>

      <div style="display:flex;justify-content:space-between;margin-top:10px;font-size:11.5px;font-weight:700;">
        <span>Playing XI (<span id="afSquadCount">11</span>/11)</span>
        <span style="font-weight:500;color:var(--text-muted);">C & VC included</span>
      </div>
      <div class="xi-grid" id="afSquadGrid"></div>

      <div class="m-actions">
        <button class="btn-secondary" id="btnCancelAddFriend">Cancel</button>
        <button class="btn-primary" id="btnSaveFriend">Add Friend</button>
      </div>
    </div>
  </div>

  <!-- LLM Permission Modal -->
  <div class="backdrop" id="permModal">
    <div class="modal">
      <h3>Use AI for Hinglish & Q&A?</h3>
      <p>Hisaab Kitaaab sends compact duel state (score, points, win chance, or your Settle It question) to an LLM to write natural Hinglish lines or translate questions into JSON queries. Exact numbers always come from code.</p>
      <input type="password" class="m-input" id="claudeKeyInput" placeholder="Optional: leave blank for server AI proxy, or paste Gemini / Groq / OpenRouter / Claude key" />
      <p style="margin-top:6px;font-size:11px;color:var(--text-muted);">Click Allow to use the hosted AI proxy (or your own key). Click Use Offline for the built-in deterministic engine.</p>
      <div class="m-actions">
        <button class="btn-secondary" id="btnPermRefuse">Use Offline</button>
        <button class="btn-primary" id="btnPermGrant">Allow</button>
      </div>
    </div>
  </div>

  <!-- How It Works Modal -->
  <div class="backdrop" id="aiModal">
    <div class="modal">
      <h3>How Hisaab Kitaaab Works</h3>
      <ul>
        <li><strong>Real Match Data:</strong> 120 legal deliveries from Cricsheet's IPL 2019 Final (<code>1181768.json</code>), ending CSK <code>148/7</code>.</li>
        <li><strong>Ball-Outcome Model:</strong> Multinomial logistic regression trained on 76,498 pre-2019 IPL chase deliveries (final held out; log loss <code>1.4766</code> vs <code>1.5135</code> baseline).</li>
        <li><strong>Win Probability:</strong> 500-run Monte Carlo chase simulation across all friends in your group.</li>
        <li><strong>Deterministic Engine:</strong> Fantasy points, differential filtering, root-for tips, spoiler buffer, and Settle It query execution.</li>
        <li><strong>Language Layer:</strong> Claude handles Hinglish banter/recaps and turns plain English questions into JSON queries.</li>
      </ul>
      <div class="m-actions">
        <button class="btn-primary" id="btnCloseAiModal">Close</button>
      </div>
    </div>
  </div>

  <script>
    const MATCH_BALLS = __MATCH_BALLS_JSON__;
    const M = __MODEL_JSON__;

    const PLAYERS = {
      fdp:  { name: 'Faf du Plessis',  short: 'du Plessis', role: 'BAT' },
      wat:  { name: 'Shane Watson',    short: 'Watson',     role: 'AR'  },
      rai:  { name: 'Suresh Raina',    short: 'Raina',      role: 'BAT' },
      ray:  { name: 'Ambati Rayudu',   short: 'Rayudu',     role: 'BAT' },
      dho:  { name: 'MS Dhoni',        short: 'Dhoni',      role: 'WK'  },
      bra:  { name: 'Dwayne Bravo',    short: 'Bravo',      role: 'AR'  },
      jad:  { name: 'Ravindra Jadeja', short: 'Jadeja',     role: 'AR'  },
      tha:  { name: 'Shardul Thakur',  short: 'Thakur',     role: 'BOWL'},
      dch:  { name: 'Deepak Chahar',   short: 'D Chahar',   role: 'BOWL'},
      harb: { name: 'Harbhajan Singh', short: 'Harbhajan',  role: 'BOWL'},
      tah:  { name: 'Imran Tahir',     short: 'Tahir',      role: 'BOWL'},
      mcc:  { name: 'M McClenaghan',   short: 'McClenaghan',role: 'BOWL'},
      kpa:  { name: 'Krunal Pandya',   short: 'Krunal',     role: 'AR'  },
      mal:  { name: 'Lasith Malinga',  short: 'Malinga',    role: 'BOWL'},
      bum:  { name: 'Jasprit Bumrah',  short: 'Bumrah',     role: 'BOWL'},
      rch:  { name: 'Rahul Chahar',    short: 'R Chahar',   role: 'BOWL'},
      har:  { name: 'Hardik Pandya',   short: 'Hardik',     role: 'AR'  },
      qdk:  { name: 'Quinton de Kock', short: 'de Kock',    role: 'WK'  }
    };

    const BATTING_ORDER = ['fdp', 'wat', 'rai', 'ray', 'dho', 'bra', 'jad', 'tha', 'dch', 'harb', 'tah'];
    const BOWLERS_BY_OVER = Array.from({ length: 20 }, (_, ov) => MATCH_BALLS.find(b => b.over === ov).bowler);
    const SELECTABLE_CODES = ['wat', 'fdp', 'rai', 'ray', 'dho', 'bra', 'jad', 'tha', 'bum', 'mal', 'rch', 'kpa', 'mcc', 'har', 'qdk', 'dch'];
    const FRIEND_COLORS = ['#10B981', '#FF8C42', '#7c3aed', '#0891b2', '#db2777', '#ca8a04'];

    const PRESETS = {
      csk_finishers: { name: 'Priya', supportTeam: 'CSK', cap: 'wat', vc: 'fdp', xi: ['wat', 'fdp', 'bum', 'bra', 'rai', 'dho', 'ray', 'mcc', 'jad', 'tha', 'qdk'] },
      mi_bowlers:    { name: 'Arjun', supportTeam: 'MI',  cap: 'bum', vc: 'rch', xi: ['bum', 'rch', 'wat', 'kpa', 'mcc', 'har', 'jad', 'tha', 'qdk', 'rai', 'dho'] },
      top_order:     { name: 'Kabir', supportTeam: 'CSK', cap: 'fdp', vc: 'wat', xi: ['fdp', 'wat', 'bum', 'kpa', 'bra', 'rai', 'dho', 'mcc', 'jad', 'tha', 'qdk'] }
    };

    const FRIENDS = [
      {
        id: 'you', name: 'YOU', supportTeam: 'MI', color: '#10B981', removable: false, cap: 'bum', vc: 'mal',
        team: { bum: 2.0, mal: 1.5, kpa: 1.0, rch: 1.0, mcc: 1.0, har: 1.0, qdk: 1.0, wat: 1.0, jad: 1.0, tha: 1.0, dch: 1.0 }
      },
      {
        id: 'parth', name: 'Parth', supportTeam: 'CSK', color: '#FF8C42', removable: false, cap: 'wat', vc: 'fdp',
        team: { wat: 2.0, fdp: 1.5, bra: 1.0, rai: 1.0, dho: 1.0, ray: 1.0, jad: 1.0, tha: 1.0, bum: 1.0, mcc: 1.0, har: 1.0 }
      }
    ];

    let focusedRivalId = 'parth';
    const TARGET = 150;
    const TOTAL_BALLS = 120;

    function getYou() { return FRIENDS[0]; }
    function getFocusedRival() { return FRIENDS.find(f => f.id === focusedRivalId) || FRIENDS[1]; }

    function computeTeamTotal(pts, teamMap) {
      let sum = 0;
      for (const code in teamMap) sum += (pts[code] || 0) * teamMap[code];
      return sum;
    }

    function formatOver(ballsCompleted) { return `${Math.floor(ballsCompleted / 6)}.${ballsCompleted % 6}`; }

    function createInitialState() {
      const pts = {}, batStats = {}, bowlStats = {};
      for (const code of Object.keys(PLAYERS)) {
        pts[code] = 0;
        batStats[code] = { r: 0, b: 0, fours: 0, sixes: 0, out: false, outDesc: '' };
        bowlStats[code] = { balls: 0, runs: 0, wkts: 0, dots: 0 };
      }
      return {
        ballIndex: 0, runs: 0, wickets: 0,
        striker: MATCH_BALLS[0].batter, nonStriker: MATCH_BALLS[0].nonStriker, nextBatIdx: 2,
        pts, batStats, bowlStats,
        lastEvent: 'CSK chasing 150 vs MI', lastEventType: 'INIT'
      };
    }

    function cloneState(st) {
      const batStats = {}, bowlStats = {};
      for (const k in st.batStats) batStats[k] = { ...st.batStats[k] };
      for (const k in st.bowlStats) bowlStats[k] = { ...st.bowlStats[k] };
      return { ...st, pts: { ...st.pts }, batStats, bowlStats };
    }

    const BALL_TABLE = [];

    function ap(prevState, ball, idx) {
      const st = cloneState(prevState);
      st.ballIndex = ball.ballNum;
      const batter = ball.batter, bowler = ball.bowler;

      st.runs += ball.totalRuns;
      st.bowlStats[bowler].balls += 1;
      st.bowlStats[bowler].runs += ball.totalRuns;
      st.batStats[batter].b += 1;
      st.batStats[batter].r += ball.batRuns;
      if (ball.batRuns === 4) st.batStats[batter].fours += 1;
      if (ball.batRuns === 6) st.batStats[batter].sixes += 1;

      let batPtsAdded = 0, bowlPtsAdded = 0;
      if (ball.batRuns > 0) {
        batPtsAdded = ball.batRuns + (ball.batRuns === 4 ? 1 : 0) + (ball.batRuns === 6 ? 2 : 0);
        st.pts[batter] += batPtsAdded;
      }
      if (ball.wicket) {
        st.wickets += 1;
        if (!ball.isRunOut) { bowlPtsAdded = 25; st.pts[bowler] += 25; st.bowlStats[bowler].wkts += 1; }
        const outCode = ball.dismissed || batter;
        st.batStats[outCode].out = true;
        st.batStats[outCode].outDesc = ball.how || 'out';
        st.nextBatIdx += 1;
      } else if (ball.totalRuns === 0) {
        bowlPtsAdded = 1; st.pts[bowler] += 1; st.bowlStats[bowler].dots += 1;
      }

      const nextBall = MATCH_BALLS[idx + 1];
      if (nextBall) { st.striker = nextBall.batter; st.nonStriker = nextBall.nonStriker; }

      const ovStr = formatOver(ball.ballNum);
      if (ball.wicket) {
        st.lastEventType = 'W';
        const outName = PLAYERS[ball.dismissed].short;
        const howTxt = ball.isRunOut ? 'run out' : `${ball.how} b ${PLAYERS[bowler].short}`;
        st.lastEvent = ball.ballNum === 120 ? `${ovStr} · ${outName} ${howTxt} — MI win by 1 run` : `${ovStr} · ${outName} out (${howTxt})`;
      } else if (ball.byes > 0 && ball.batRuns === 0) {
        st.lastEventType = 'BYE';
        st.lastEvent = `${ovStr} · ${ball.totalRuns} extra${ball.totalRuns > 1 ? 's' : ''}`;
      } else if (ball.batRuns === 6) {
        st.lastEventType = '6';
        st.lastEvent = `${ovStr} · SIX by ${PLAYERS[batter].short} off ${PLAYERS[bowler].short}`;
      } else if (ball.batRuns === 4) {
        st.lastEventType = '4';
        st.lastEvent = `${ovStr} · FOUR by ${PLAYERS[batter].short} off ${PLAYERS[bowler].short}`;
      } else if (ball.totalRuns === 0) {
        st.lastEventType = '0';
        st.lastEvent = `${ovStr} · Dot ball (${PLAYERS[bowler].short} to ${PLAYERS[batter].short})`;
      } else {
        st.lastEventType = String(ball.batRuns);
        st.lastEvent = `${ovStr} · ${ball.totalRuns} run${ball.totalRuns > 1 ? 's' : ''} (${PLAYERS[batter].short})`;
      }

      BALL_TABLE.push({
        ballNum: ball.ballNum, overNum: ball.over + 1, overStr: ovStr,
        batter, bowler, batRuns: ball.batRuns, extras: ball.extras, totalRuns: ball.totalRuns,
        isDot: !ball.wicket && ball.totalRuns === 0, wicket: ball.wicket, dismissed: ball.dismissed, isRunOut: ball.isRunOut,
        batPts: batPtsAdded, bowlPts: bowlPtsAdded
      });
      return st;
    }

    const H = [createInitialState()];
    for (let i = 0; i < TOTAL_BALLS; i++) H.push(ap(H[i], MATCH_BALLS[i], i));

    function getBallDeltaBetween(ballIdx, friendA, friendB) {
      if (ballIdx <= 0) return 0;
      const prev = H[ballIdx - 1].pts, cur = H[ballIdx].pts;
      return (computeTeamTotal(cur, friendA.team) - computeTeamTotal(prev, friendA.team)) -
             (computeTeamTotal(cur, friendB.team) - computeTeamTotal(prev, friendB.team));
    }

    function getFriendBallDelta(ballIdx, friend) {
      if (ballIdx <= 0) return 0;
      return computeTeamTotal(H[ballIdx].pts, friend.team) - computeTeamTotal(H[ballIdx - 1].pts, friend.team);
    }

    function probs(ballIdx, runs, wkts) {
      const ov = Math.floor(ballIdx / 6), rem = TOTAL_BALLS - ballIdx;
      const crr = ballIdx > 0 ? Math.min(20, (runs / ballIdx) * 6) : 7.5;
      const rrr = rem > 0 ? Math.min(36, (Math.max(0, TARGET - runs) / rem) * 6) : 36;
      const x = [ballIdx / 120, wkts / 10, crr, rrr, ov < 6 ? 1 : 0, ov >= 15 ? 1 : 0];
      const xs = new Array(6);
      for (let k = 0; k < 6; k++) xs[k] = (x[k] - M.mean[k]) / M.scale[k];

      const logits = new Array(7);
      let maxL = -Infinity;
      for (let c = 0; c < 7; c++) {
        const row = M.coef[c]; let z = M.intercept[c];
        for (let k = 0; k < 6; k++) z += row[k] * xs[k];
        logits[c] = z; if (z > maxL) maxL = z;
      }
      const exps = new Array(7); let sum = 0;
      for (let c = 0; c < 7; c++) { const e = Math.exp(logits[c] - maxL); exps[c] = e; sum += e; }
      for (let c = 0; c < 7; c++) exps[c] /= sum;
      return exps;
    }

    function createRng(seed) {
      let s = seed >>> 0;
      return function () {
        s = (s + 0x6D2B79F5) >>> 0;
        let t = Math.imul(s ^ (s >>> 15), 1 | s);
        t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
      };
    }

    function simGroup(ballIndex, numSims = 500) {
      const s = H[ballIndex], nf = FRIENDS.length;
      const baseScores = FRIENDS.map(f => computeTeamTotal(s.pts, f.team));
      const rivalIdx = Math.max(1, FRIENDS.findIndex(f => f.id === focusedRivalId));

      if (ballIndex >= TOTAL_BALLS || s.runs >= TARGET || s.wickets >= 10) {
        const maxS = Math.max(...baseScores);
        const winners = baseScores.filter(v => Math.abs(v - maxS) < 1e-6).length;
        const groupProbs = baseScores.map(v => Math.abs(v - maxS) < 1e-6 ? Math.round((1 / winners) * 100) : 0);
        const h2h = baseScores[0] > baseScores[rivalIdx] ? 100 : baseScores[0] < baseScores[rivalIdx] ? 0 : 50;
        return { groupProbs, h2h };
      }

      const rng = createRng(424242 + ballIndex * 97);
      const groupWins = new Array(nf).fill(0);
      let h2hWins = 0;

      for (let k = 0; k < numSims; k++) {
        let r = s.runs, w = s.wickets, st = s.striker, nst = s.nonStriker, nb = s.nextBatIdx;
        const sc = baseScores.slice();

        for (let b = ballIndex; b < TOTAL_BALLS; b++) {
          if (r >= TARGET || w >= 10) break;
          const pr = probs(b, r, w), u = rng();
          let acc = 0, ci = 6;
          for (let c = 0; c < 7; c++) { acc += pr[c]; if (u <= acc) { ci = c; break; } }
          const cls = M.classes[ci], bowl = BOWLERS_BY_OVER[Math.floor(b / 6)];

          if (cls === 'W') {
            w += 1;
            for (let fi = 0; fi < nf; fi++) sc[fi] += 25 * (FRIENDS[fi].team[bowl] || 0);
            if (nb < BATTING_ORDER.length) st = BATTING_ORDER[nb++];
          } else {
            const rr = Number(cls);
            if (rr === 0) {
              for (let fi = 0; fi < nf; fi++) sc[fi] += 1 * (FRIENDS[fi].team[bowl] || 0);
            } else {
              r += rr;
              const bPts = rr + (rr === 4 ? 1 : rr === 6 ? 2 : 0);
              for (let fi = 0; fi < nf; fi++) sc[fi] += bPts * (FRIENDS[fi].team[st] || 0);
            }
            if (rr % 2 === 1) { const tmp = st; st = nst; nst = tmp; }
          }
          if ((b + 1) % 6 === 0) { const tmp = st; st = nst; nst = tmp; }
        }

        let maxS = -Infinity, ties = 0;
        for (let fi = 0; fi < nf; fi++) {
          if (sc[fi] > maxS) { maxS = sc[fi]; ties = 1; }
          else if (sc[fi] === maxS) ties += 1;
        }
        for (let fi = 0; fi < nf; fi++) if (sc[fi] === maxS) groupWins[fi] += 1 / ties;
        if (sc[0] > sc[rivalIdx]) h2hWins += 1;
        else if (sc[0] === sc[rivalIdx]) h2hWins += 0.5;
      }

      return { groupProbs: groupWins.map(w => Math.round((w / numSims) * 100)), h2h: Math.round((h2hWins / numSims) * 100) };
    }

    let pc = new Array(TOTAL_BALLS + 1).fill(null);
    let sim500Cache = {}, top3Swings = [], curveReady = false, timelineGeneration = 0;

    function getSim500(i) { if (!sim500Cache[i]) sim500Cache[i] = simGroup(i, 500); return sim500Cache[i]; }
    function getWinChance(i) { return getSim500(i).groupProbs[0]; }

    function pressure(i) {
      const t = H[i], left = TOTAL_BALLS - i;
      if (!left || t.runs >= TARGET || t.wickets >= 10) return { label: 'Over', rrr: 0, cls: 'st-bal' };
      const rrr = ((TARGET - t.runs) / left) * 6;
      if (rrr < 8) return { label: 'Comfortable', rrr, cls: 'st-comf' };
      if (rrr < 10) return { label: 'Balanced', rrr, cls: 'st-bal' };
      if (rrr < 12) return { label: 'Tense', rrr, cls: 'st-tense' };
      return { label: 'Desperate', rrr, cls: 'st-desp' };
    }

    function recomputeTimelineAsync(doneCb) {
      timelineGeneration += 1;
      const gen = timelineGeneration;
      pc = new Array(TOTAL_BALLS + 1).fill(null); sim500Cache = {}; top3Swings = []; curveReady = false;
      let cursor = 0;
      function step() {
        if (gen !== timelineGeneration) return;
        const end = Math.min(TOTAL_BALLS + 1, cursor + 15);
        for (; cursor < end; cursor++) pc[cursor] = simGroup(cursor, 200).groupProbs[0];
        if (cursor <= TOTAL_BALLS) setTimeout(step, 0);
        else {
          const prelim = [];
          for (let j = 1; j <= TOTAL_BALLS; j++) prelim.push({ j, d: pc[j] - pc[j - 1] });
          prelim.sort((a, b) => Math.abs(b.d) - Math.abs(a.d));
          for (const cand of prelim.slice(0, 6)) { pc[cand.j] = getWinChance(cand.j); pc[cand.j - 1] = getWinChance(cand.j - 1); }
          const swings = [];
          for (let j = 1; j <= TOTAL_BALLS; j++) swings.push({ j, d: pc[j] - pc[j - 1] });
          swings.sort((a, b) => Math.abs(b.d) - Math.abs(a.d));
          top3Swings = swings.slice(0, 3);
          curveReady = true;
          doneCb();
        }
      }
      setTimeout(step, 0);
    }

    const AGENT_TOOLS = {
      get_duel_state(ballIdx = currentBall) {
        const s = H[ballIdx], you = getYou(), rival = getFocusedRival();
        const youPts = computeTeamTotal(s.pts, you.team), rivalPts = computeTeamTotal(s.pts, rival.team);
        const simRes = getSim500(ballIdx), pr = pressure(ballIdx);
        return {
          ball: ballIdx, over: formatOver(ballIdx), score: `${s.runs}/${s.wickets}`,
          group_size: FRIENDS.length, focused_rival: rival.name,
          you_points: Number(youPts.toFixed(1)), rival_points: Number(rivalPts.toFixed(1)),
          lead_vs_rival: Number((youPts - rivalPts).toFixed(1)),
          group_win_chance_pct: simRes.groupProbs[0], h2h_win_chance_pct: simRes.h2h,
          pressure: pr.label, rrr: Number(pr.rrr.toFixed(2))
        };
      },
      get_swing(ballIdx = currentBall) {
        if (ballIdx <= 0) return { ball: 0, event: 'Match start', point_delta: 0, win_swing_pct: 0, is_big_swing: false };
        const s = H[ballIdx], rival = getFocusedRival();
        const winSwing = getWinChance(ballIdx) - getWinChance(ballIdx - 1);
        return { ball: ballIdx, over: formatOver(ballIdx), event: s.lastEvent, point_delta: Number(getBallDeltaBetween(ballIdx, getYou(), rival).toFixed(1)), win_swing_pct: winSwing, is_big_swing: Math.abs(winSwing) >= 20 };
      },
      get_differentials(ballIdx = currentBall) {
        const s = H[ballIdx], you = getYou(), rival = getFocusedRival();
        return Object.keys(PLAYERS)
          .filter(c => (you.team[c] || 0) !== (rival.team[c] || 0))
          .map(c => { const raw = s.pts[c] || 0; return { player: PLAYERS[c].short, raw_pts: raw, net_vs_rival: Number((raw * ((you.team[c] || 0) - (rival.team[c] || 0))).toFixed(1)) }; })
          .sort((a, b) => Math.abs(b.net_vs_rival) - Math.abs(a.net_vs_rival)).slice(0, 5);
      }
    };

    let currentBall = 0, currentTab = 'duel', isPlaying = false, playSpeed = 1, playTimer = null;
    let showShared = false, peekSpoilers = false, showLedger = false, showTrace = false, themeMode = 'dark';
    let claudePermission = null, pendingAction = null, claudeApiKey = '', lastProviderLabel = 'Gemini', lastRoastText = '';
    const autoAgentHandled = new Set(), settleHistoryItems = [];
    const el = (id) => document.getElementById(id);

    function isGeminiKey(k) { return k.startsWith('AIza') || k.startsWith('AQ.'); }

    function getProviderLabel() {
      if (!claudeApiKey) return lastProviderLabel || 'Server AI';
      if (isGeminiKey(claudeApiKey)) return 'Gemini';
      if (claudeApiKey.startsWith('gsk_')) return 'Groq';
      if (claudeApiKey.startsWith('sk-or-')) return 'OpenRouter';
      return 'Claude';
    }

    async function callClaudeRaw(systemPrompt, userPrompt, maxTokens = 200) {
      // 0. If no client-side key is supplied, use the secure server-side proxy (/api/llm)
      if (!claudeApiKey) {
        const resp = await fetch('/api/llm', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ systemPrompt, userPrompt, maxTokens })
        });
        if (!resp.ok) throw new Error(`Proxy HTTP ${resp.status}`);
        const data = await resp.json();
        if (data?.provider) lastProviderLabel = data.provider;
        return (data?.text || '').trim();
      }

      // 1. Google Gemini (AIza... or AQ... Express key)
      if (isGeminiKey(claudeApiKey)) {
        for (const model of ['gemini-2.5-flash', 'gemini-2.0-flash']) {
          const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${encodeURIComponent(claudeApiKey)}`;
          const genCfg = model.startsWith('gemini-2.5')
            ? { maxOutputTokens: Math.max(512, maxTokens), thinkingConfig: { thinkingBudget: 0 } }
            : { maxOutputTokens: Math.max(512, maxTokens) };
          const resp = await fetch(url, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              system_instruction: { parts: [{ text: systemPrompt }] },
              contents: [{ role: 'user', parts: [{ text: userPrompt }] }],
              generationConfig: genCfg
            })
          });
          if (resp.status === 404) continue;
          if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
          const data = await resp.json();
          return (data?.candidates?.[0]?.content?.parts?.[0]?.text || '').trim();
        }
        throw new Error('Gemini model unavailable');
      }

      // 2. Groq (Free Tier at console.groq.com, key starts with gsk_)
      if (claudeApiKey.startsWith('gsk_')) {
        const resp = await fetch('https://api.groq.com/openai/v1/chat/completions', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${claudeApiKey}` },
          body: JSON.stringify({
            model: 'llama-3.3-70b-versatile',
            max_tokens: maxTokens,
            messages: [{ role: 'system', content: systemPrompt }, { role: 'user', content: userPrompt }]
          })
        });
        if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
        const data = await resp.json();
        return (data?.choices?.[0]?.message?.content || '').trim();
      }

      // 3. OpenRouter (Free models at openrouter.ai, key starts with sk-or-)
      if (claudeApiKey.startsWith('sk-or-')) {
        const resp = await fetch('https://openrouter.ai/api/v1/chat/completions', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${claudeApiKey}` },
          body: JSON.stringify({
            model: 'meta-llama/llama-3.3-70b-instruct:free',
            max_tokens: maxTokens,
            messages: [{ role: 'system', content: systemPrompt }, { role: 'user', content: userPrompt }]
          })
        });
        if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
        const data = await resp.json();
        return (data?.choices?.[0]?.message?.content || '').trim();
      }

      // 4. Anthropic Claude (key starts with sk-ant-)
      const resp = await fetch('https://api.anthropic.com/v1/messages', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'x-api-key': claudeApiKey, 'anthropic-version': '2023-06-01', 'anthropic-dangerous-direct-browser-access': 'true' },
        body: JSON.stringify({ model: 'claude-3-5-sonnet-20241022', max_tokens: maxTokens, system: systemPrompt, messages: [{ role: 'user', content: userPrompt }] })
      });
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      const data = await resp.json();
      return (data?.content?.[0]?.text || '').trim();
    }

    function requestPermissionOrRun(fn) {
      if (claudePermission === null) {
        pendingAction = fn;
        el('claudeKeyInput').value = claudeApiKey;
        el('permModal').classList.add('open');
      } else fn(claudePermission === 'granted');
    }

    let showScorecardManual = null; // null = auto (opens at 120), true/false = manual override
    let isDraggingSlider = false;
    let prevAnimBall = -1, prevLeadSide = null, prevYouPtsVal = 0, prevRivalPtsVal = 0;

    function triggerFx(node, cls) {
      if (!node || !node.classList) return;
      node.classList.remove(cls);
      void node.offsetWidth;
      node.classList.add(cls);
    }

    function renderAll() {
      const snap = H[currentBall];
      renderHeader(snap);
      renderHero(snap);
      renderCheerFor(snap);
      renderScorecard(snap);
      renderTimeline();
      renderDifferentials(snap);
      renderSpoilerShield();
      renderBanterFeed();
      renderSettleContext(snap);
      renderDock();
      prevAnimBall = currentBall;
    }

    function renderHeader(snap) {
      const ovStr = formatOver(currentBall);
      el('hdrScore').textContent = `${snap.runs}/${snap.wickets}`;
      el('hdrOvers').textContent = `(${ovStr} ov)`;
      el('hdrSub').textContent = FRIENDS.length > 2 ? `MI vs CSK · ${FRIENDS.length}-Friend League` : 'MI vs CSK · IPL 2019 Final';

      const strip = document.querySelector('.score-strip');
      if (prevAnimBall !== -1 && currentBall > prevAnimBall && currentBall > 0) {
        const lastB = MATCH_BALLS[currentBall - 1];
        if (lastB.wicket) triggerFx(strip, 'fx-wicket');
        else if (lastB.batRuns === 4 || lastB.batRuns === 6) triggerFx(strip, 'fx-boundary');
      }

      const remRuns = Math.max(0, TARGET - snap.runs), remBalls = TOTAL_BALLS - currentBall;
      el('hdrNeed').textContent = currentBall === TOTAL_BALLS
        ? '🏆 MI 149/8 beat CSK 148/7 by 1 run'
        : `MI 149/8 · Target 150 · Need ${remRuns} off ${remBalls}`;

      const sStat = snap.batStats[snap.striker], nsStat = snap.batStats[snap.nonStriker];
      el('hdrBatters').innerHTML = `🏏 <strong>${PLAYERS[snap.striker].short}*</strong> ${sStat.r}(${sStat.b}) · ${PLAYERS[snap.nonStriker].short} ${nsStat.r}(${nsStat.b})`;

      const bowlCode = currentBall < TOTAL_BALLS ? BOWLERS_BY_OVER[Math.floor(currentBall / 6)] : BOWLERS_BY_OVER[19];
      const bStat = snap.bowlStats[bowlCode];
      el('hdrBowler').textContent = `⚾ ${PLAYERS[bowlCode].short} ${bStat.wkts}/${bStat.runs}`;

      const overStart = currentBall === 0 ? 0 : (currentBall % 6 === 0 ? currentBall - 6 : Math.floor(currentBall / 6) * 6);
      const overWrap = el('hdrThisOver');
      let html = '<span class="over-lbl">This over</span>';
      if (currentBall === 0) html += '<span style="font-size:10.5px;color:rgba(255,255,255,0.65);">0.1 coming up</span>';
      else {
        for (let b = overStart; b < currentBall; b++) {
          const ball = MATCH_BALLS[b];
          let cls = 'b-pill', txt = String(ball.totalRuns);
          if (ball.wicket) { cls += ' w'; txt = 'W'; }
          else if (ball.extras > 0 && ball.batRuns === 0) { cls += ' ex'; txt = `${ball.totalRuns}E`; }
          else if (ball.batRuns === 4) { cls += ' f4'; txt = '4'; }
          else if (ball.batRuns === 6) { cls += ' s6'; txt = '6'; }
          else if (ball.totalRuns === 0) txt = '0';
          html += `<span class="${cls}">${txt}</span>`;
        }
      }
      overWrap.innerHTML = html;
    }

    function renderScorecard(snap) {
      const card = el('scorecardCard');
      const shouldShow = showScorecardManual !== null ? showScorecardManual : (currentBall === TOTAL_BALLS);
      card.style.display = shouldShow ? 'block' : 'none';
      el('btnToggleScorecard').textContent = shouldShow ? 'Hide Card' : 'Scorecard';
      if (!shouldShow) return;

      const ranked = FRIENDS.map(f => ({ name: f.name, team: f.supportTeam, pts: computeTeamTotal(snap.pts, f.team) }))
        .sort((a, b) => b.pts - a.pts);
      const extrasTotal = MATCH_BALLS.slice(0, currentBall).reduce((a, b) => a + b.extras, 0);

      const batters = BATTING_ORDER.filter(c => snap.batStats[c].b > 0 || snap.batStats[c].out || c === snap.striker || c === snap.nonStriker);
      const bowlers = ['mcc', 'kpa', 'mal', 'bum', 'rch', 'har'].filter(c => snap.bowlStats[c].balls > 0);

      const bannerTxt = currentBall === TOTAL_BALLS
        ? `🏆 MI won by 1 run (MI 149/8 vs CSK 148/7) · League #1: ${ranked[0].name} (${ranked[0].pts.toFixed(1)} pts)`
        : `Live Scorecard at ${formatOver(currentBall)} ov · CSK ${snap.runs}/${snap.wickets} (Target 150)`;

      el('scorecardBody').innerHTML = `
        <div class="sc-banner">${bannerTxt}</div>
        <div class="sc-sub">CSK Batting</div>
        <table class="sc-tbl">
          <thead><tr><th>Batter</th><th>R</th><th>B</th><th>4s</th><th>6s</th><th>SR</th><th>Pts</th></tr></thead>
          <tbody>
            ${batters.map(c => {
              const bs = snap.batStats[c];
              const sr = bs.b > 0 ? ((bs.r / bs.b) * 100).toFixed(1) : '0.0';
              const status = bs.out ? bs.outDesc : ((c === snap.striker || c === snap.nonStriker) ? 'not out*' : 'not out');
              return `<tr>
                <td><strong>${PLAYERS[c].short}</strong><span class="sc-out-desc">${status}</span></td>
                <td class="num"><strong>${bs.r}</strong></td>
                <td class="num">${bs.b}</td>
                <td class="num">${bs.fours}</td>
                <td class="num">${bs.sixes}</td>
                <td class="num">${sr}</td>
                <td class="num">${snap.pts[c] || 0}</td>
              </tr>`;
            }).join('')}
            <tr><td><strong>Extras</strong></td><td class="num" colspan="5" style="text-align:left;">${extrasTotal} (byes/lb/wd/nb)</td><td class="num">—</td></tr>
            <tr><td><strong>Total</strong></td><td class="num" colspan="5" style="text-align:left;"><strong>${snap.runs}/${snap.wickets}</strong> (${formatOver(currentBall)} ov)</td><td class="num">—</td></tr>
          </tbody>
        </table>
        <div class="sc-sub">MI Bowling</div>
        <table class="sc-tbl">
          <thead><tr><th>Bowler</th><th>O</th><th>R</th><th>W</th><th>Econ</th><th>Dots</th><th>Pts</th></tr></thead>
          <tbody>
            ${bowlers.map(c => {
              const bw = snap.bowlStats[c];
              const ovs = `${Math.floor(bw.balls / 6)}.${bw.balls % 6}`;
              const econ = bw.balls > 0 ? ((bw.runs / bw.balls) * 6).toFixed(2) : '0.00';
              return `<tr>
                <td><strong>${PLAYERS[c].short}</strong></td>
                <td class="num">${ovs}</td>
                <td class="num">${bw.runs}</td>
                <td class="num"><strong>${bw.wkts}</strong></td>
                <td class="num">${econ}</td>
                <td class="num">${bw.dots}</td>
                <td class="num">${snap.pts[c] || 0}</td>
              </tr>`;
            }).join('')}
          </tbody>
        </table>
      `;
    }

    function renderHero(snap) {
      const you = getYou(), rival = getFocusedRival();
      const simRes = getSim500(currentBall);
      const p = simRes.groupProbs[0];
      const prevP = currentBall > 0 ? getWinChance(currentBall - 1) : p;
      const swing = p - prevP;
      const isGroup = FRIENDS.length > 2;

      el('heroCardTitle').textContent = isGroup ? `League Win Chance (${FRIENDS.length})` : 'Your Win Chance';
      el('winEyebrow').textContent = isGroup ? `Chance to finish #1 overall` : `Chance to beat ${rival.name} from here`;

      const winEl = el('winPct');
      winEl.textContent = `${p}%`;
      winEl.className = 'win-num num ' + (p >= 50 ? 'up' : p < (100 / FRIENDS.length) ? 'down' : '');

      const pr = pressure(currentBall);
      const pBadge = el('pressureBadge');
      pBadge.className = `status-tag ${pr.cls} num`;
      pBadge.textContent = pr.label === 'Over' ? `Final · ${snap.runs}/${snap.wickets}` : `RRR ${pr.rrr.toFixed(2)} · ${pr.label}`;

      const h2hLine = el('h2hSubLine');
      if (isGroup) { h2hLine.style.display = 'block'; h2hLine.textContent = `Head-to-head vs ${rival.name}: ${simRes.h2h}%`; }
      else h2hLine.style.display = 'none';

      const swingWrap = el('swingBadgeWrap');
      swingWrap.innerHTML = (currentBall > 0 && Math.abs(swing) >= 20)
        ? `<span class="swing-pill ${swing > 0 ? 'up' : 'down'} num">⚡ ${swing > 0 ? '+' : ''}${swing}% swing</span>`
        : '';

      const gBoard = el('groupBoard');
      if (isGroup) {
        gBoard.style.display = 'flex';
        const ranked = FRIENDS.map((f, idx) => ({ friend: f, pts: computeTeamTotal(snap.pts, f.team), winP: simRes.groupProbs[idx] }))
          .sort((a, b) => b.pts - a.pts || b.winP - a.winP);

        gBoard.innerHTML = ranked.map((row, rIdx) => {
          const f = row.friend, isFocus = f.id === rival.id;
          const supCls = f.supportTeam === 'MI' ? 'fan-mi' : 'fan-csk';
          return `
            <div class="g-row ${isFocus ? 'focused' : ''}" data-focus-rival="${f.id}">
              <span class="g-rank num">#${rIdx + 1}</span>
              <div class="g-info">
                <div class="g-name">${f.name} <span class="fan-tag ${supCls}">${f.supportTeam}</span></div>
                <div class="g-meta">C: ${PLAYERS[f.cap].short} · VC: ${PLAYERS[f.vc].short}</div>
              </div>
              <span class="g-prob num">${row.winP}%</span>
              <span class="g-pts num" style="color:${f.color};">${row.pts.toFixed(1)}</span>
              ${f.removable ? `<button class="g-del" data-remove-friend="${f.id}" title="Remove">×</button>` : '<span></span>'}
            </div>
          `;
        }).join('');
      } else {
        gBoard.style.display = 'none';
      }

      const youPts = computeTeamTotal(snap.pts, you.team), rivalPts = computeTeamTotal(snap.pts, rival.team);
      const diff = youPts - rivalPts;
      el('youPts').textContent = youPts.toFixed(1);
      el('youCvcTag').textContent = `C: ${PLAYERS[you.cap].short} · VC: ${PLAYERS[you.vc].short}`;
      el('youFanBadge').className = `fan-tag ${you.supportTeam === 'MI' ? 'fan-mi' : 'fan-csk'}`;
      el('youFanBadge').textContent = you.supportTeam;

      el('rivalNameLabel').textContent = rival.name;
      el('rivalFanBadge').className = `fan-tag ${rival.supportTeam === 'MI' ? 'fan-mi' : 'fan-csk'}`;
      el('rivalFanBadge').textContent = rival.supportTeam;
      el('rivalCvcTag').textContent = `C: ${PLAYERS[rival.cap].short} · VC: ${PLAYERS[rival.vc].short}`;
      el('rivalPts').textContent = rivalPts.toFixed(1);
      el('rivalPts').style.color = rival.color;
      el('tugRival').style.background = rival.color;

      const leadPill = el('duelLeadPill');
      const curLeadSide = Math.abs(diff) < 0.05 ? 'tied' : (diff > 0 ? 'you' : 'rival');
      if (curLeadSide === 'tied') { leadPill.className = 'lead-chip num'; leadPill.textContent = 'TIED'; }
      else if (curLeadSide === 'you') { leadPill.className = 'lead-chip you num'; leadPill.textContent = `You +${diff.toFixed(1)}`; }
      else { leadPill.className = 'lead-chip rival num'; leadPill.textContent = `${rival.name} +${Math.abs(diff).toFixed(1)}`; }

      if (prevAnimBall !== -1 && currentBall !== prevAnimBall) {
        if (youPts !== prevYouPtsVal) triggerFx(el('youPts'), 'fx-pop');
        if (rivalPts !== prevRivalPtsVal) triggerFx(el('rivalPts'), 'fx-pop');
        if (prevLeadSide && curLeadSide !== prevLeadSide) triggerFx(leadPill, 'fx-pop');
      }
      prevLeadSide = curLeadSide;
      prevYouPtsVal = youPts;
      prevRivalPtsVal = rivalPts;

      const clamped = Math.max(-50, Math.min(50, diff));
      el('tugYou').style.width = `${(50 + (clamped / 50) * 38).toFixed(1)}%`;

      const bDelta = getBallDeltaBetween(currentBall, you, rival);
      const dStr = currentBall === 0 ? '0/120' : (bDelta === 0 ? '0.0 pts' : `${bDelta > 0 ? '+' : ''}${bDelta.toFixed(1)} pts`);
      el('lastBallBanner').innerHTML = `<span>${snap.lastEvent}</span><span class="card-sub num">${dStr}</span>`;

      const svg = el('probChart'), W = 440, Hh = 104, padX = 8, padY = 10;
      const plotW = W - padX * 2, plotH = Hh - padY * 2;
      const xFor = (b) => padX + (b / TOTAL_BALLS) * plotW;
      const yFor = (v) => padY + ((100 - v) / 100) * plotH;

      let playedPath = '', areaPath = '', tpMarkers = '';
      if (curveReady) {
        for (let b = 0; b <= currentBall; b++) {
          const val = pc[b] !== null ? pc[b] : p;
          const x = xFor(b).toFixed(1), y = yFor(val).toFixed(1);
          playedPath += `${b === 0 ? 'M' : 'L'} ${x} ${y} `;
          if (b > 0) {
            const prevV = pc[b - 1] !== null ? pc[b - 1] : val;
            const sw = val - prevV;
            if (Math.abs(sw) >= 15) {
              const mCol = sw > 0 ? 'var(--you)' : 'var(--rival)';
              tpMarkers += `<circle cx="${x}" cy="${y}" r="3.1" fill="${mCol}" stroke="var(--bg-card)" stroke-width="1.2" />`;
            }
          }
        }
        if (currentBall > 0) {
          areaPath = `${playedPath} L ${xFor(currentBall).toFixed(1)} ${(Hh - padY).toFixed(1)} L ${xFor(0).toFixed(1)} ${(Hh - padY).toFixed(1)} Z`;
        }
      }
      const curX = xFor(currentBall).toFixed(1), curY = yFor(p).toFixed(1);
      const lineCol = p >= (100 / FRIENDS.length) ? 'var(--you)' : 'var(--rival)';

      svg.innerHTML = `
        <defs>
          <linearGradient id="probAreaGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="${lineCol}" stop-opacity="0.24" />
            <stop offset="100%" stop-color="${lineCol}" stop-opacity="0.01" />
          </linearGradient>
        </defs>
        <line x1="${padX}" y1="${yFor(50)}" x2="${W - padX}" y2="${yFor(50)}" stroke="var(--border-strong)" stroke-dasharray="3 3" stroke-width="1" />
        <text x="${padX + 2}" y="${(yFor(50) - 3).toFixed(1)}" fill="var(--text-muted)" font-size="8.5" font-weight="700">50%</text>
        ${areaPath ? `<path d="${pathSafe(areaPath)}" fill="url(#probAreaGrad)" />` : ''}
        ${playedPath ? `<path d="${pathSafe(playedPath)}" fill="none" stroke="${lineCol}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" />` : ''}
        ${tpMarkers}
        <line x1="${curX}" y1="${padY}" x2="${curX}" y2="${Hh - padY}" stroke="${lineCol}" stroke-width="1" opacity="0.55" />
        <circle cx="${curX}" cy="${curY}" r="4.5" fill="${lineCol}" stroke="var(--bg-card)" stroke-width="1.6" />
      `;
    }

    function pathSafe(d) { return d.trim(); }

    function renderCheerFor(snap) {
      const you = getYou(), rival = getFocusedRival();
      el('cheerVsTag').textContent = `vs ${rival.name}`;
      if (currentBall >= TOTAL_BALLS || snap.runs >= TARGET || snap.wickets >= 10) {
        el('cheerMatchup').innerHTML = `<span>Innings over</span><span class="num">20.0 ov</span>`;
        el('cheerContent').innerHTML = `<div class="card-sub">Match complete — scrub earlier to see ball-by-ball cheer tips.</div>`;
        return;
      }

      const nextBall = MATCH_BALLS[currentBall], bowler = nextBall.bowler, striker = nextBall.batter;
      el('cheerMatchup').innerHTML = `<span>Next: <strong>${PLAYERS[bowler].short}</strong> to <strong>${PLAYERS[striker].short}</strong></span><span class="num">${formatOver(currentBall + 1)}</span>`;

      const batNet = (you.team[striker] || 0) - (rival.team[striker] || 0);
      const bowlNet = (you.team[bowler] || 0) - (rival.team[bowler] || 0);
      const outcomes = [
        { label: 'Wicket', delta: 25 * bowlNet },
        { label: 'Dot', delta: 1 * bowlNet },
        { label: '1 Run', delta: 1 * batNet },
        { label: '4 Runs', delta: 5 * batNet },
        { label: '6 Runs', delta: 8 * batNet }
      ];

      if (!outcomes.some(o => Math.abs(o.delta) > 0.01)) {
        el('cheerContent').innerHTML = `<div class="card-sub">Same multipliers as ${rival.name} on both ${PLAYERS[bowler].short} and ${PLAYERS[striker].short} — neutral ball.</div>`;
        return;
      }

      let bestYou = outcomes[0], bestRival = outcomes[0];
      for (const o of outcomes) { if (o.delta > bestYou.delta) bestYou = o; if (o.delta < bestRival.delta) bestRival = o; }

      el('cheerContent').innerHTML = `
        <div class="cheer-pair">
          <div class="cheer-tile you">
            <div class="ct-lbl">Best for you</div>
            <div class="ct-val">${bestYou.delta > 0 ? bestYou.label : 'Safe ball'}</div>
            <div class="ct-sub num">${bestYou.delta > 0 ? `+${bestYou.delta.toFixed(1)} vs ${rival.name}` : `Limits ${rival.name}`}</div>
          </div>
          <div class="cheer-tile rival">
            <div class="ct-lbl">Helps ${rival.name}</div>
            <div class="ct-val">${bestRival.delta < 0 ? bestRival.label : 'None'}</div>
            <div class="ct-sub num">${bestRival.delta < 0 ? `${bestRival.delta.toFixed(1)} swing` : 'You hold edge'}</div>
          </div>
        </div>
        <div class="outcomes-grid">
          ${outcomes.map(o => {
            let cls = 'oc-cell';
            if (o === bestYou && o.delta > 0) cls += ' best-y';
            else if (o === bestRival && o.delta < 0) cls += ' best-r';
            const col = o.delta > 0 ? 'var(--you)' : o.delta < 0 ? 'var(--rival)' : 'var(--text-muted)';
            return `<div class="${cls}"><div class="oc-k">${o.label}</div><div class="oc-v num" style="color:${col};">${o.delta > 0 ? '+' : ''}${o.delta.toFixed(1)}</div></div>`;
          }).join('')}
        </div>
      `;
    }

    function renderTimeline() {
      const list = el('timelineList');
      if (!curveReady) { list.innerHTML = `<div class="card-sub">Calculating swings...</div>`; return; }
      const soFar = [];
      for (let j = 1; j <= currentBall; j++) {
        soFar.push({ j, d: pc[j] - pc[j - 1] });
      }
      soFar.sort((a, b) => Math.abs(b.d) - Math.abs(a.d));
      const topPlayed = soFar.slice(0, 3);
      if (!topPlayed.length) {
        list.innerHTML = `<div class="card-sub">Turning points appear as big swings happen in the chase.</div>`;
        return;
      }
      list.innerHTML = topPlayed.map(sw => {
        const s = H[sw.j], col = sw.d >= 0 ? 'var(--you)' : 'var(--rival)';
        return `
          <div class="tp-row ${currentBall === sw.j ? 'cur' : ''}" data-jump="${sw.j}">
            <span class="tp-ov num">${formatOver(sw.j)}</span>
            <div>
              <div class="tp-txt">${s.lastEvent.replace(/^\d+\.\d+\s·\s/, '')}</div>
              <div class="tp-sub num">${s.runs}/${s.wickets} · Win chance ${pc[sw.j]}%</div>
            </div>
            <span class="tp-delta num" style="color:${col};">${sw.d > 0 ? '+' : ''}${sw.d}%</span>
          </div>
        `;
      }).join('');
    }

    function renderDifferentials(snap) {
      const you = getYou(), rival = getFocusedRival();
      const sw = el('rivalSwitcher');
      if (FRIENDS.length > 2) {
        sw.style.display = 'flex';
        sw.innerHTML = FRIENDS.slice(1).map(f => `<button class="r-pill ${f.id === rival.id ? 'active' : ''}" data-focus-rival="${f.id}">vs ${f.name}</button>`).join('');
      } else sw.style.display = 'none';

      el('diffMultHdr').textContent = `You / ${rival.name}`;
      const allCodes = Array.from(new Set([...Object.keys(you.team), ...Object.keys(rival.team)]));
      const rows = allCodes.map(code => {
        const yM = you.team[code] || 0, rM = rival.team[code] || 0, raw = snap.pts[code] || 0;
        return { code, meta: PLAYERS[code], yM, rM, raw, net: raw * (yM - rM), isDiff: yM !== rM };
      });
      const list = showShared ? rows : rows.filter(r => r.isDiff);
      list.sort((a, b) => (a.isDiff !== b.isDiff ? (a.isDiff ? -1 : 1) : Math.abs(b.net) - Math.abs(a.net) || b.raw - a.raw));

      const sharedCount = rows.filter(r => !r.isDiff).length;
      el('btnToggleShared').textContent = showShared ? `Hide ${sharedCount} shared` : `Show ${sharedCount} shared`;
      const fmtM = (m) => m === 0 ? '—' : m === 2 ? '2x' : m === 1.5 ? '1.5x' : '1x';

      el('diffList').innerHTML = list.map(r => {
        const col = r.net > 0 ? 'var(--you)' : r.net < 0 ? rival.color : 'var(--text-muted)';
        return `
          <div class="diff-r ${r.isDiff ? '' : 'shared'}">
            <div class="diff-name">${r.meta.short}<span class="diff-role">${r.meta.role}</span></div>
            <div class="diff-mult num">${fmtM(r.yM)} / ${fmtM(r.rM)}</div>
            <div class="diff-raw num">${r.raw}</div>
            <div class="diff-net num" style="color:${col};">${r.net > 0 ? '+' : ''}${r.net.toFixed(1)}</div>
          </div>
        `;
      }).join('');
    }

    function renderSpoilerShield() {
      const lagSec = Number(el('lagSlider').value), ahead = Math.round(lagSec / 4);
      el('lagVal').textContent = `${lagSec}s (${ahead} ball${ahead === 1 ? '' : 's'})`;
      const endBall = Math.min(TOTAL_BALLS, currentBall + ahead), blocked = [];
      for (let b = currentBall; b < endBall; b++) {
        const ball = MATCH_BALLS[b];
        if (ball.wicket || ball.batRuns === 4 || ball.batRuns === 6 || ball.byes >= 4) {
          blocked.push(ball.wicket ? `${formatOver(ball.ballNum)} W (${PLAYERS[ball.dismissed].short})`
            : ball.byes >= 4 ? `${formatOver(ball.ballNum)} ${ball.byes}B`
            : `${formatOver(ball.ballNum)} ${ball.batRuns}`);
        }
      }
      const badge = el('shieldBadge');
      badge.textContent = `🛡️ ${blocked.length} held`;
      badge.className = 'shield-count num' + (blocked.length > 0 ? ' warn' : '');
      el('shieldNote').querySelector('span').textContent = ahead === 0
        ? '0s delay — synced live with group chat'
        : `Holding alerts ${lagSec}s ahead of your stream`;
      const peek = el('spoilerPeek');
      if (peekSpoilers) { peek.style.display = 'block'; peek.textContent = blocked.length ? `Buffered: ${blocked.join(', ')}` : 'No boundaries or wickets in buffer.'; }
      else peek.style.display = 'none';
    }

    async function runCatchMeUp(granted) {
      const panel = el('recapPanel');
      panel.style.display = 'block';
      const s = H[currentBall], you = getYou(), rival = getFocusedRival();
      const youPts = computeTeamTotal(s.pts, you.team), rivalPts = computeTeamTotal(s.pts, rival.team);
      const diff = youPts - rivalPts, winP = getWinChance(currentBall);

      const localSwings = [];
      for (let j = 1; j <= currentBall; j++) {
        const prev = pc[j - 1] !== null ? pc[j - 1] : getWinChance(j - 1);
        const cur = pc[j] !== null ? pc[j] : getWinChance(j);
        localSwings.push({ j, d: cur - prev, ov: formatOver(j), ev: H[j].lastEvent });
      }
      localSwings.sort((a, b) => Math.abs(b.d) - Math.abs(a.d));
      const topSoFar = localSwings.slice(0, 3);
      const topDiff = AGENT_TOOLS.get_differentials(currentBall)[0];

      const templateRecap = () => {
        if (currentBall === 0) return `CSK chase hasn't started yet (0/0, target 150). Your win chance vs ${rival.name} opens at ${winP}%.`;
        const leadTxt = diff >= 0 ? `ahead of ${rival.name} by ${diff.toFixed(1)} pts` : `behind ${rival.name} by ${Math.abs(diff).toFixed(1)} pts`;
        const swTxt = topSoFar.length ? topSoFar.map(x => `${x.ov} (${x.d > 0 ? '+' : ''}${x.d}%: ${x.ev.replace(/^\d+\.\d+\s·\s/, '')})`).join('; ') : 'steady overs';
        const diffTxt = topDiff ? ` Top differential: ${topDiff.player} (${topDiff.net_vs_rival > 0 ? '+' : ''}${topDiff.net_vs_rival} pts).` : '';
        return `At ${formatOver(currentBall)} ov (CSK ${s.runs}/${s.wickets}), you are ${leadTxt} (${youPts.toFixed(1)} vs ${rivalPts.toFixed(1)}). Big moments: ${swTxt}.${diffTxt} Win chance: ${winP}%.`;
      };

      if (!granted) {
        panel.innerHTML = `<div class="recap-meta">Catch Me Up · ${formatOver(currentBall)} ov · Offline</div>${templateRecap()}`;
        return;
      }

      panel.innerHTML = `<div class="recap-meta">Catch Me Up · Generating AI recap...</div><span style="color:var(--text-muted);">Summarizing match state & differentials...</span>`;
      try {
        const facts = JSON.stringify({ over: formatOver(currentBall), score: `${s.runs}/${s.wickets}`, balls_left: TOTAL_BALLS - currentBall, you_pts: youPts.toFixed(1), rival: rival.name, rival_pts: rivalPts.toFixed(1), win_chance: `${winP}%`, top_differential: topDiff, top_swings: topSoFar });
        const txt = await callClaudeRaw('Summarize this fantasy duel in 3 concise Hinglish lines using ONLY the provided exact facts. Explain what shifted the duel and who decides it.', `Recap: ${facts}`, 180);
        panel.innerHTML = `<div class="recap-meta">Catch Me Up · ${formatOver(currentBall)} ov · ${getProviderLabel()}</div>${txt}`;
      } catch {
        panel.innerHTML = `<div class="recap-meta">Catch Me Up · ${formatOver(currentBall)} ov · Rule Fallback</div>${templateRecap()}`;
      }
    }

    function ruleBanterForBall(bIdx) {
      const you = getYou(), rival = getFocusedRival();
      const pCur = pc[bIdx] !== null ? pc[bIdx] : getWinChance(bIdx);
      const pPrev = pc[bIdx - 1] !== null ? pc[bIdx - 1] : getWinChance(bIdx - 1);
      const swing = pCur - pPrev, delta = getBallDeltaBetween(bIdx, you, rival);
      if (Math.abs(delta) < 6 && Math.abs(swing) < 20) return null;

      const ball = MATCH_BALLS[bIdx - 1], ov = formatOver(bIdx);
      const swTxt = Math.abs(swing) >= 20 ? ` ⚡ (${swing > 0 ? '+' : ''}${swing}% swing)` : '';
      if (ball.wicket) {
        const youUp = Math.abs(swing) >= 20 ? swing > 0 : delta >= 0;
        return {
          ov, delta, fav: youUp ? 'you' : 'rival',
          text: youUp ? `🔥 ${PLAYERS[ball.dismissed].short} out! ${rival.name} ke group chat mein sannata 🤫${swTxt}`
            : `💔 ${PLAYERS[ball.dismissed].short} gaya — pressure badh gaya 😬${swTxt}`
        };
      }
      return {
        ov, delta, fav: delta >= 0 ? 'you' : 'rival',
        text: delta >= 0 ? `💥 ${PLAYERS[ball.batter].short} (${delta > 0 ? '+' : ''}${delta.toFixed(1)} vs ${rival.name}) — hisaab barabar ho raha hai! 📈${swTxt}`
          : `😅 ${rival.name} ko +${Math.abs(delta).toFixed(1)} pts mile is ball pe.${swTxt}`
      };
    }

    const CHAT_STORAGE_KEY = 'hisaab_group_chat_v1';
    let chatMessages = [];
    try {
      const saved = localStorage.getItem(CHAT_STORAGE_KEY);
      if (saved) chatMessages = JSON.parse(saved) || [];
    } catch {}

    function escapeHtml(str) {
      return String(str).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    }

    function saveChatMessages() {
      try { localStorage.setItem(CHAT_STORAGE_KEY, JSON.stringify(chatMessages.slice(-80))); } catch {}
    }

    function sendChatMessage(rawText) {
      const text = String(rawText || '').trim();
      if (!text) return;
      const sender = getYou();
      const now = new Date();
      const timeLabel = now.toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' });
      chatMessages.push({
        id: 'c_' + Date.now() + '_' + Math.floor(Math.random() * 1000),
        senderId: sender.id,
        senderName: sender.name,
        team: sender.supportTeam || 'MI',
        color: sender.color || '#009e73',
        text,
        ball: currentBall,
        ov: formatOver(currentBall),
        timeLabel,
        seq: Date.now()
      });
      saveChatMessages();
      renderBanterFeed(true);
    }

    function renderBanterFeed(scrollBottom = false) {
      const items = [];
      for (let b = 1; b <= currentBall; b++) {
        const line = ruleBanterForBall(b);
        if (line) items.push({ kind: 'event', ball: b, seq: b, ...line });
      }
      for (const m of chatMessages) {
        items.push({ kind: 'chat', ...m });
      }
      items.sort((a, b) => (a.ball - b.ball) || ((a.seq || 0) - (b.seq || 0)));

      const clearBtn = el('btnClearChat');
      if (clearBtn) clearBtn.style.display = chatMessages.length ? 'inline' : 'none';

      const feed = el('banterFeed');
      if (!items.length) {
        feed.innerHTML = `<div class="b-msg"><div class="b-meta"><span>0.0 ov · Pre-match</span><span>Group ready</span></div>Send a message below or tap a quick reaction — no AI needed. Big moments also appear here.</div>`;
        return;
      }
      feed.innerHTML = items.map(it => {
        if (it.kind === 'chat') {
          const isYou = it.senderId === 'you';
          const cls = isYou ? 'chat-you' : 'chat-user';
          const bStyle = isYou ? '' : `style="border-left-color:${it.color};"`;
          const fanCls = it.team === 'CSK' ? 'fan-csk' : 'fan-mi';
          return `<div class="b-msg ${cls}" ${bStyle}>
            <div class="b-meta">
              <span class="b-sender-row"><span class="b-dot" style="background:${it.color};"></span>${escapeHtml(it.senderName)} <span class="fan-tag ${fanCls}">${escapeHtml(it.team)}</span></span>
              <span>${it.ov} ov · ${escapeHtml(it.timeLabel || '')} <button type="button" class="b-del" data-del-chat="${it.id}" title="Delete message">×</button></span>
            </div>
            <div>${escapeHtml(it.text)}</div>
          </div>`;
        }
        return `<div class="b-msg ${it.fav}"><div class="b-meta"><span>${it.ov} ov · Live moment</span><span class="num">${it.delta > 0 ? '+' : ''}${it.delta.toFixed(1)} pts</span></div><div>${it.text}</div></div>`;
      }).join('');
      if (scrollBottom) feed.scrollTop = feed.scrollHeight;
    }

    async function agent(granted, triggerSource = 'manual') {
      const btn = el('btnRoast'), out = el('roastOutput'), status = el('roastStatusText'), copyBtn = el('btnCopyRoast');
      el('btnRoast').textContent = `🔥 Roast ${getFocusedRival().name}`;

      function runLocalAgent() {
        const st = AGENT_TOOLS.get_duel_state(currentBall);
        const sw = AGENT_TOOLS.get_swing(currentBall);
        const diffs = AGENT_TOOLS.get_differentials(currentBall);
        let decision = 'SILENCE', msg = '';
        const rivalTeam = getFocusedRival().supportTeam || 'CSK';
        if (currentBall === 0 || (!sw.is_big_swing && Math.abs(sw.point_delta) < 6 && triggerSource === 'auto')) {
          decision = 'SILENCE';
          msg = `🤫 Quiet ball (${sw.over} ov) — staying silent.`;
        } else if (st.group_win_chance_pct >= 55 || sw.win_swing_pct >= 15) {
          decision = 'ROAST';
          msg = currentBall === 120
            ? `🏆 ${st.focused_rival} bhai, tera ${rivalTeam} 1 run se haara aur tu ${st.lead_vs_rival.toFixed(1)} pts se! Malinga ne last ball pe hisaab barabar kar diya! ☕🔥`
            : `😂🔥 ${st.focused_rival} (${rivalTeam}), ${st.group_win_chance_pct}% win chance mera hai aur ${diffs[0].player} (${diffs[0].net_vs_rival > 0 ? '+' : ''}${diffs[0].net_vs_rival} net) game chala raha hai! 🤫`;
        } else if (sw.win_swing_pct <= -15 || st.group_win_chance_pct < 35) {
          decision = 'CONSOLATION';
          msg = `💪 Sambhal ja — ${st.group_win_chance_pct}% chance hai (${st.pressure}), abhi ${TOTAL_BALLS - currentBall} balls baaki hain! 🏏🔥`;
        } else {
          decision = 'ROAST';
          msg = `🎯 Score ${st.score}, sirf ${Math.abs(st.lead_vs_rival).toFixed(1)} pts ka farq (${st.group_win_chance_pct}%)! ${st.focused_rival} apna calculator nikal le! 😎🔥`;
        }
        lastRoastText = msg;
        out.textContent = msg;
        out.style.display = 'block';
        copyBtn.style.display = decision === 'SILENCE' ? 'none' : 'inline-flex';
        status.textContent = `${decision.toLowerCase()} · ${granted ? 'offline fallback' : 'offline mode'}`;
      }

      if (!granted) { runLocalAgent(); return; }

      btn.disabled = true; btn.textContent = 'Thinking...';
      const sysPrompt = `You are Hisaab Kitaaab's Banter Agent. Tools: get_duel_state, get_swing, get_differentials. Reply ONLY JSON: {"type":"tool","name":...} or {"type":"final","decision":"ROAST"|"CONSOLATION"|"SILENCE","message":"<=25 word Hinglish WhatsApp line with 2-3 fitting emojis, or empty if SILENCE"}.`;
      const history = [`Ball ${currentBall}/120 (${triggerSource}).`];
      try {
        for (let step = 0; step < 4; step++) {
          const raw = await callClaudeRaw(sysPrompt, history.join('\n\n'), 180);
          const parsed = JSON.parse(raw.match(/\{[\s\S]*\}/)[0]);
          if (parsed.type === 'tool' && AGENT_TOOLS[parsed.name]) {
            const res = AGENT_TOOLS[parsed.name](currentBall);
            history.push(`Tool ${parsed.name}: ${JSON.stringify(res)}`);
          } else if (parsed.type === 'final') {
            const dec = parsed.decision || 'ROAST';
            const msg = dec === 'SILENCE' ? '🤫 Quiet ball — staying silent.' : (parsed.message || '');
            lastRoastText = msg;
            out.textContent = msg;
            out.style.display = 'block';
            copyBtn.style.display = dec === 'SILENCE' ? 'none' : 'inline-flex';
            status.textContent = `${dec.toLowerCase()} · ${getProviderLabel()}`;
            return;
          }
        }
        runLocalAgent();
      } catch { runLocalAgent(); }
      finally { btn.disabled = false; btn.textContent = `🔥 Roast ${getFocusedRival().name}`; }
    }

    function renderSettleContext(snap) {
      el('settleContextLine').textContent = `At ${formatOver(currentBall)} ov · CSK ${snap.runs}/${snap.wickets} · ${FRIENDS.map(f => f.name).join(', ')}`;
      if (showLedger) renderLedger();
    }

    function renderLedger() {
      const wrap = el('ledgerWrap');
      const slice = BALL_TABLE.slice(Math.max(0, currentBall - 12), currentBall).reverse();
      if (!slice.length) { wrap.innerHTML = `<div class="card-sub" style="padding-top:6px;">No deliveries yet at 0.0 ov.</div>`; return; }
      wrap.innerHTML = `
        <table class="ledger-tbl">
          <thead><tr><th>Ov</th><th>Batter</th><th>Bowler</th><th>Runs</th><th>Wkt</th><th>Pts</th></tr></thead>
          <tbody>
            ${slice.map(r => `<tr>
              <td class="num">${r.overStr}</td>
              <td>${PLAYERS[r.batter].short}</td>
              <td>${PLAYERS[r.bowler].short}</td>
              <td class="num">${r.totalRuns}${r.extras ? ` (${r.extras}e)` : ''}</td>
              <td>${r.wicket ? PLAYERS[r.dismissed].short : '—'}</td>
              <td class="num">${r.batPts}/${r.bowlPts}</td>
            </tr>`).join('')}
          </tbody>
        </table>
      `;
    }

    function executeStructuredQuery(q) {
      if (!q || q.intent === 'unknown') {
        return { ok: false, text: q?.reason || "Couldn't match that to this IPL 2019 Final contest. Try captains, Bumrah's dots, death overs, or comparing everyone." };
      }
      const s = H[currentBall];

      if (q.intent === 'group_totals') {
        const bars = FRIENDS.map(f => ({ label: f.name, val: computeTeamTotal(s.pts, f.team), color: f.color })).sort((a, b) => b.val - a.val);
        return { ok: true, text: `Standings at ${formatOver(currentBall)} ov: ${bars.map((b, i) => `#${i + 1} ${b.label} (${b.val.toFixed(1)})`).join(' · ')}.`, bars };
      }
      if (q.intent === 'captain_compare') {
        const bars = FRIENDS.map(f => ({ label: `${f.name} (${PLAYERS[f.cap].short})`, val: (s.pts[f.cap] || 0) * 2.0, color: f.color })).sort((a, b) => b.val - a.val);
        return { ok: true, text: `${bars[0].label} earned the most captain points up to ${formatOver(currentBall)} ov (${bars[0].val.toFixed(1)} pts).`, bars };
      }
      if (q.intent === 'phase_compare') {
        const minOv = q.overMin || 16, maxOv = q.overMax || 20;
        const bars = FRIENDS.map(f => {
          let sum = 0;
          for (const r of BALL_TABLE) if (r.ballNum <= currentBall && r.overNum >= minOv && r.overNum <= maxOv) sum += getFriendBallDelta(r.ballNum, f);
          return { label: f.name, val: sum, color: f.color };
        }).sort((a, b) => b.val - a.val);
        return { ok: true, text: `Overs ${minOv}–${maxOv} (up to ball ${currentBall}): ${bars[0].label} led with ${bars[0].val.toFixed(1)} pts.`, bars };
      }
      if (q.intent === 'player_metric') {
        const pCode = q.player;
        if (!PLAYERS[pCode]) return { ok: false, text: `Unknown player "${pCode}".` };
        const slice = BALL_TABLE.filter(r => r.ballNum <= currentBall);
        let rawVal = 0, desc = '';
        if (q.metric === 'dots') {
          const dots = slice.filter(r => r.bowler === pCode && r.isDot).length;
          rawVal = dots; desc = `${PLAYERS[pCode].name} bowled ${dots} dot ball${dots === 1 ? '' : 's'} (${rawVal} raw pts)`;
        } else if (q.metric === 'wickets') {
          const wkts = slice.filter(r => r.bowler === pCode && r.wicket && !r.isRunOut).length;
          rawVal = wkts * 25; desc = `${PLAYERS[pCode].name} took ${wkts} bowler wicket${wkts === 1 ? '' : 's'} (${rawVal} raw pts)`;
        } else {
          rawVal = s.pts[pCode] || 0; desc = `${PLAYERS[pCode].name} scored ${rawVal} raw pts`;
        }
        const bars = FRIENDS.map(f => ({ label: `${f.name} (${f.team[pCode] || 0}x)`, val: rawVal * (f.team[pCode] || 0), color: f.color }));
        return { ok: true, text: `Up to ${formatOver(currentBall)} ov: ${desc}.`, bars };
      }
      return { ok: false, text: 'Unsupported query.' };
    }

    function fallbackParseSettleQuestion(text) {
      const t = text.toLowerCase();
      if (t.includes('captain') || t.includes('cap')) return { intent: 'captain_compare' };
      if (t.includes('compare') || t.includes('everyone') || t.includes('standings') || t.includes('leaderboard')) return { intent: 'group_totals' };
      if (t.includes('death') || t.includes('last') || t.includes('16-20')) return { intent: 'phase_compare', overMin: 16, overMax: 20 };
      if (t.includes('powerplay') || t.includes('1-6')) return { intent: 'phase_compare', overMin: 1, overMax: 6 };
      const aliases = { watson:'wat', bumrah:'bum', malinga:'mal', bravo:'bra', 'du plessis':'fdp', faf:'fdp', raina:'rai', dhoni:'dho', krunal:'kpa', rayudu:'ray', chahar:'rch', jadeja:'jad', thakur:'tha', hardik:'har', mcclenaghan:'mcc' };
      for (const [k, code] of Object.entries(aliases)) {
        if (t.includes(k)) return { intent: 'player_metric', player: code, metric: t.includes('dot') ? 'dots' : (t.includes('wicket') || t.includes('wkt')) ? 'wickets' : 'total' };
      }
      return { intent: 'unknown', reason: "That doesn't match any player or stat in the IPL 2019 Final (MI vs CSK)." };
    }

    function renderSettleHistory() {
      const box = el('settleHistory');
      el('btnClearSettle').style.display = settleHistoryItems.length ? 'inline' : 'none';
      if (!settleHistoryItems.length) {
        box.innerHTML = `<div class="card-sub">Pick a question above or type your own to settle it with exact match numbers.</div>`;
        return;
      }
      box.innerHTML = settleHistoryItems.map(item => {
        if (!item.res.ok) return `<div class="verdict-item"><div class="v-q">${item.q}</div><div class="card-sub">${item.res.text}</div></div>`;
        const maxVal = Math.max(1, ...item.res.bars.map(b => b.val));
        return `
          <div class="verdict-item">
            <div class="v-q">${item.q} · ${item.ov} ov</div>
            <div class="v-ans">${item.res.text}</div>
            <div class="v-bars">
              ${item.res.bars.map(b => `
                <div class="v-bar-row">
                  <span>${b.label}</span>
                  <div class="v-track"><div class="v-fill" style="width:${((b.val / maxVal) * 100).toFixed(1)}%;background:${b.color};"></div></div>
                  <span class="num" style="text-align:right;">${b.val.toFixed(1)}</span>
                </div>
              `).join('')}
            </div>
          </div>
        `;
      }).join('');
    }

    async function handleSettleIt(question, granted) {
      let queryObj = null;
      if (granted) {
        try {
          const sys = `Convert a user question about an IPL 2019 Final (CSK chase) fantasy league into ONLY valid JSON. Player codes: wat, bum, fdp, bra, mal, jad, dch, rai, dho, kpa, ray, rch, tha, mcc, har, qdk. Schemas: {"intent":"captain_compare"}, {"intent":"group_totals"}, {"intent":"phase_compare","overMin":16,"overMax":20}, {"intent":"player_metric","player":"bum","metric":"dots"|"wickets"|"total"}, {"intent":"unknown","reason":"..."}. Return ONLY JSON.`;
          const raw = await callClaudeRaw(sys, question, 110);
          queryObj = JSON.parse(raw.match(/\{[\s\S]*\}/)[0]);
        } catch { queryObj = fallbackParseSettleQuestion(question); }
      } else queryObj = fallbackParseSettleQuestion(question);
      settleHistoryItems.unshift({ q: question, ov: formatOver(currentBall), res: executeStructuredQuery(queryObj) });
      renderSettleHistory();
    }

    function populateAddFriendModal(presetKey = 'csk_finishers') {
      const p = PRESETS[presetKey];
      const existingNames = new Set(FRIENDS.map(f => f.name.toLowerCase()));
      el('afNameInput').value = !existingNames.has(p.name.toLowerCase()) ? p.name : `Friend ${FRIENDS.length + 1}`;
      el('afTeamSelect').value = p.supportTeam || 'CSK';

      const capSel = el('afCapSelect'), vcSel = el('afVcSelect');
      const optsHtml = SELECTABLE_CODES.map(c => `<option value="${c}">${PLAYERS[c].short} (${PLAYERS[c].role})</option>`).join('');
      capSel.innerHTML = optsHtml; vcSel.innerHTML = optsHtml;
      capSel.value = p.cap; vcSel.value = p.vc;

      el('afSquadGrid').innerHTML = SELECTABLE_CODES.map(c => `
        <label class="xi-item">
          <input type="checkbox" value="${c}" ${p.xi.includes(c) ? 'checked' : ''} />
          <span>${PLAYERS[c].short}</span>
        </label>
      `).join('');
      updateDraftCount();
    }

    function updateDraftCount() {
      const checked = el('afSquadGrid').querySelectorAll('input:checked').length;
      el('afSquadCount').textContent = String(checked);
      el('afSquadCount').style.color = checked === 11 ? 'var(--you)' : 'var(--danger)';
    }

    el('btnOpenAddFriend').addEventListener('click', () => {
      if (FRIENDS.length >= 6) { alert('Up to 6 friends supported.'); return; }
      populateAddFriendModal('csk_finishers');
      el('addFriendModal').classList.add('open');
    });

    el('afPresetRow').addEventListener('click', (e) => {
      const btn = e.target.closest('[data-preset]'); if (!btn) return;
      el('afPresetRow').querySelectorAll('.preset-b').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      populateAddFriendModal(btn.dataset.preset);
    });
    el('afSquadGrid').addEventListener('change', updateDraftCount);
    el('btnCancelAddFriend').addEventListener('click', () => el('addFriendModal').classList.remove('open'));

    el('btnSaveFriend').addEventListener('click', () => {
      const name = (el('afNameInput').value || '').trim() || `Friend ${FRIENDS.length + 1}`;
      const cap = el('afCapSelect').value, vc = el('afVcSelect').value;
      if (cap === vc) { alert('Captain and Vice-Captain must be different.'); return; }
      const xi = Array.from(el('afSquadGrid').querySelectorAll('input:checked')).map(i => i.value);
      if (!xi.includes(cap)) xi.push(cap);
      if (!xi.includes(vc)) xi.push(vc);
      while (xi.length < 11) { const next = SELECTABLE_CODES.find(c => !xi.includes(c)); if (!next) break; xi.push(next); }
      const finalXi = xi.slice(0, 11);
      if (!finalXi.includes(cap)) finalXi[finalXi.length - 1] = cap;
      if (!finalXi.includes(vc)) finalXi[finalXi.length - 2] = vc;
      const team = {}; for (const c of finalXi) team[c] = c === cap ? 2.0 : c === vc ? 1.5 : 1.0;

      const newId = 'f_' + Date.now();
      FRIENDS.push({ id: newId, name, supportTeam: el('afTeamSelect').value || 'CSK', color: FRIEND_COLORS[FRIENDS.length % FRIEND_COLORS.length], removable: true, cap, vc, team });
      focusedRivalId = newId;
      el('addFriendModal').classList.remove('open');
      recomputeTimelineAsync(() => renderAll());
      renderAll();
    });

    document.addEventListener('click', (e) => {
      const delBtn = e.target.closest('[data-remove-friend]');
      if (delBtn) {
        e.stopPropagation();
        const id = delBtn.dataset.removeFriend, idx = FRIENDS.findIndex(f => f.id === id);
        if (idx > 1) { FRIENDS.splice(idx, 1); if (focusedRivalId === id) focusedRivalId = FRIENDS[1].id; recomputeTimelineAsync(() => renderAll()); renderAll(); }
        return;
      }
      const focusEl = e.target.closest('[data-focus-rival]');
      if (focusEl && focusEl.dataset.focusRival !== 'you') {
        focusedRivalId = focusEl.dataset.focusRival;
        el('btnRoast').textContent = `🔥 Roast ${getFocusedRival().name}`;
        renderAll();
      }
    });

    function switchTab(tabName) {
      currentTab = tabName;
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.toggle('active', b.dataset.tab === tabName));
      el('pane-duel').classList.toggle('active', tabName === 'duel');
      el('pane-settle').classList.toggle('active', tabName === 'settle');
      el('pane-how').classList.toggle('active', tabName === 'how');
    }

    document.querySelectorAll('.tab-btn').forEach(btn => {
      btn.addEventListener('click', () => switchTab(btn.dataset.tab));
    });

    function renderDock() {
      const ovStr = formatOver(currentBall);
      el('dockBallCounter').textContent = `${ovStr} ov · ${currentBall}/${TOTAL_BALLS}`;
      const slider = el('ballSlider');
      if (!isDraggingSlider && Number(slider.value) !== currentBall) {
        slider.value = currentBall;
      }
      slider.style.setProperty('--pct', `${((currentBall / TOTAL_BALLS) * 100).toFixed(1)}%`);
      el('playLabel').textContent = isPlaying ? 'Pause' : 'Play';
      el('playIcon').innerHTML = isPlaying
        ? '<path d="M6 5h4v14H6zm8 0h4v14h-4z"/>'
        : '<path d="M8 5v14l11-7z"/>';

      document.querySelectorAll('.ov-tick').forEach(t => {
        const b = Number(t.dataset.overBall);
        t.classList.toggle('active', currentBall >= b && (b === 120 || currentBall < b + 30));
      });
    }

    function setBall(idx) {
      const prev = currentBall;
      currentBall = Math.max(0, Math.min(TOTAL_BALLS, idx));
      renderAll();
      if (currentBall > prev && currentBall > 0 && claudePermission === 'granted' && !autoAgentHandled.has(currentBall)) {
        const sw = getWinChance(currentBall) - getWinChance(currentBall - 1);
        if (Math.abs(sw) >= 20) { autoAgentHandled.add(currentBall); agent(true, 'auto'); }
      }
    }

    function stopPlay() { isPlaying = false; if (playTimer) { clearInterval(playTimer); playTimer = null; } renderDock(); }
    function startPlay() {
      if (currentBall >= TOTAL_BALLS) currentBall = 0;
      isPlaying = true; if (playTimer) clearInterval(playTimer);
      playTimer = setInterval(() => { if (currentBall >= TOTAL_BALLS) { stopPlay(); return; } setBall(currentBall + 1); }, Math.round(900 / playSpeed));
      renderDock();
    }

    el('btnPlay').addEventListener('click', () => (isPlaying ? stopPlay() : startPlay()));
    el('btnPrev').addEventListener('click', () => { stopPlay(); setBall(currentBall - 1); });
    el('btnNext').addEventListener('click', () => { stopPlay(); setBall(currentBall + 1); });
    el('btnPrevOv').addEventListener('click', () => {
      stopPlay();
      const target = currentBall % 6 === 0 ? Math.max(0, currentBall - 6) : Math.floor(currentBall / 6) * 6;
      setBall(target);
    });
    el('btnNextOv').addEventListener('click', () => {
      stopPlay();
      const target = Math.min(TOTAL_BALLS, (Math.floor(currentBall / 6) + 1) * 6);
      setBall(target);
    });
    const jumpLastOver = () => { stopPlay(); setBall(114); };
    el('btnLastOver').addEventListener('click', jumpLastOver);
    el('btnHeroLastOver').addEventListener('click', jumpLastOver);

    const sliderEl = el('ballSlider');
    const onSliderScrub = (e) => { stopPlay(); setBall(Number(e.target.value)); };
    sliderEl.addEventListener('pointerdown', () => { isDraggingSlider = true; });
    sliderEl.addEventListener('touchstart', () => { isDraggingSlider = true; }, { passive: true });
    window.addEventListener('pointerup', () => { isDraggingSlider = false; });
    window.addEventListener('touchend', () => { isDraggingSlider = false; });
    sliderEl.addEventListener('input', onSliderScrub);
    sliderEl.addEventListener('change', (e) => { isDraggingSlider = false; onSliderScrub(e); });

    document.querySelectorAll('.ov-tick').forEach(tick => {
      tick.addEventListener('click', () => { stopPlay(); setBall(Number(tick.dataset.overBall)); });
    });

    document.querySelectorAll('.spd').forEach(btn => {
      btn.addEventListener('click', () => {
        playSpeed = Number(btn.dataset.speed);
        document.querySelectorAll('.spd').forEach(b => b.classList.remove('on'));
        btn.classList.add('on');
        if (isPlaying) startPlay();
      });
    });

    const chartSvg = el('probChart');
    const chartTip = el('chartTooltip');
    const ballFromPointer = (clientX) => {
      const rect = chartSvg.getBoundingClientRect();
      return Math.round(Math.max(0, Math.min(1, (clientX - rect.left) / rect.width)) * TOTAL_BALLS);
    };
    chartSvg.addEventListener('pointermove', (e) => {
      const b = Math.min(currentBall, ballFromPointer(e.clientX));
      const snapB = H[b];
      const wp = pc[b] !== null ? pc[b] : getWinChance(b);
      chartTip.style.display = 'block';
      chartTip.textContent = `${formatOver(b)} ov · ${snapB.runs}/${snapB.wickets} · Win ${wp}%`;
    });
    chartSvg.addEventListener('pointerleave', () => { chartTip.style.display = 'none'; });
    chartSvg.addEventListener('click', (e) => {
      stopPlay();
      setBall(ballFromPointer(e.clientX));
    });

    el('timelineList').addEventListener('click', (e) => {
      const row = e.target.closest('[data-jump]'); if (!row) return;
      stopPlay(); setBall(Number(row.dataset.jump));
    });

    el('btnToggleShared').addEventListener('click', () => { showShared = !showShared; renderDifferentials(H[currentBall]); });
    el('lagSlider').addEventListener('input', renderSpoilerShield);
    el('btnPeekSpoilers').addEventListener('click', () => { peekSpoilers = !peekSpoilers; el('btnPeekSpoilers').textContent = peekSpoilers ? 'Hide' : 'Peek'; renderSpoilerShield(); });
    el('btnToggleLedger').addEventListener('click', () => { showLedger = !showLedger; el('ledgerWrap').style.display = showLedger ? 'block' : 'none'; el('btnToggleLedger').textContent = showLedger ? 'Hide' : 'Show recent'; if (showLedger) renderLedger(); });
    const wireCardToggle = (btnId, bodyId, extraOnOpen) => {
      el(btnId).addEventListener('click', () => {
        const body = el(bodyId);
        const open = body.style.display === 'none';
        body.style.display = open ? 'block' : 'none';
        el(btnId).textContent = open ? 'Hide' : 'Show';
        if (extraOnOpen) extraOnOpen(open);
      });
    };
    wireCardToggle('btnToggleTimeline', 'timelineBody');
    wireCardToggle('btnToggleDiff', 'diffBody', (open) => { el('btnToggleShared').style.display = open ? 'inline' : 'none'; });
    wireCardToggle('btnToggleChat', 'chatBody');
    wireCardToggle('btnToggleShield', 'shieldBody');
    el('btnClearSettle').addEventListener('click', () => { settleHistoryItems.length = 0; renderSettleHistory(); });
    el('btnCatchMeUp').addEventListener('click', () => requestPermissionOrRun((granted) => runCatchMeUp(granted)));
    el('btnRoast').addEventListener('click', () => requestPermissionOrRun((granted) => agent(granted, 'manual')));

    el('chatQuickRow').addEventListener('click', (e) => {
      const rx = e.target.closest('[data-rx]');
      if (!rx) return;
      sendChatMessage(rx.dataset.rx);
    });
    el('chatForm').addEventListener('submit', (e) => {
      e.preventDefault();
      const inp = el('chatInput');
      if (!inp.value.trim()) return;
      sendChatMessage(inp.value);
      inp.value = '';
    });
    el('banterFeed').addEventListener('click', (e) => {
      const del = e.target.closest('[data-del-chat]');
      if (!del) return;
      chatMessages = chatMessages.filter(m => m.id !== del.dataset.delChat);
      saveChatMessages();
      renderBanterFeed();
    });
    el('btnClearChat').addEventListener('click', () => {
      chatMessages = [];
      saveChatMessages();
      renderBanterFeed();
    });

    el('settleForm').addEventListener('submit', (e) => { e.preventDefault(); const q = el('settleInput').value.trim(); if (!q) return; requestPermissionOrRun((granted) => handleSettleIt(q, granted)); });
    document.querySelectorAll('.q-chip').forEach(ch => ch.addEventListener('click', () => { el('settleInput').value = ch.dataset.q; requestPermissionOrRun((granted) => handleSettleIt(ch.dataset.q, granted)); }));

    el('btnPermGrant').addEventListener('click', () => { claudeApiKey = el('claudeKeyInput').value.trim(); claudePermission = 'granted'; el('permModal').classList.remove('open'); if (pendingAction) { const fn = pendingAction; pendingAction = null; fn(true); } });
    el('btnPermRefuse').addEventListener('click', () => { claudePermission = 'refused'; el('permModal').classList.remove('open'); if (pendingAction) { const fn = pendingAction; pendingAction = null; fn(false); } });
    el('btnCopyRoast').addEventListener('click', async () => { if (!lastRoastText) return; try { await navigator.clipboard.writeText(lastRoastText); el('btnCopyRoast').textContent = '✅ Copied'; setTimeout(() => (el('btnCopyRoast').textContent = '📋 Copy'), 1400); } catch {} });

    el('btnTheme').addEventListener('click', () => {
      if (themeMode === 'dark') { themeMode = 'light'; document.documentElement.setAttribute('data-theme', 'light'); el('btnTheme').textContent = 'Dark'; }
      else { themeMode = 'dark'; document.documentElement.setAttribute('data-theme', 'dark'); el('btnTheme').textContent = 'Light'; }
    });

    el('btnToggleScorecard').addEventListener('click', () => {
      const cur = showScorecardManual !== null ? showScorecardManual : (currentBall === TOTAL_BALLS);
      showScorecardManual = !cur;
      renderScorecard(H[currentBall]);
    });
    el('btnHideScorecard').addEventListener('click', () => {
      showScorecardManual = false;
      renderScorecard(H[currentBall]);
    });
    el('btnViewMode').addEventListener('click', () => {
      const isMob = document.body.classList.toggle('mobile-view');
      el('btnViewMode').textContent = isMob ? 'Website View' : 'Mobile View';
    });
    el('btnCloseAiModal').addEventListener('click', () => el('aiModal').classList.remove('open'));
    ['aiModal', 'permModal', 'addFriendModal'].forEach(mid => el(mid).addEventListener('click', (e) => { if (e.target === el(mid)) el(mid).classList.remove('open'); }));

    pc[0] = getSim500(0).h2h;
    renderAll();
    recomputeTimelineAsync(() => { renderHero(H[currentBall]); renderTimeline(); renderBanterFeed(); });
  </script>
</body>
</html>
"""

final_html = (
    html_template
    .replace("__MATCH_BALLS_JSON__", json.dumps(match_balls, separators=(",", ":")))
    .replace("__MODEL_JSON__", json.dumps(model_json, separators=(",", ":")))
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(final_html)

print("Generated cleaner index.html successfully. Size:", len(final_html), "bytes")
