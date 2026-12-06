import csv
import glob
import json
import os

files = sorted(glob.glob("ipl_json/*.json"))
rows = []
held_out = 0
matches_used = 0

for fp in files:
    base = os.path.basename(fp)
    # Leave out the IPL 2019 Final (1181768.json / 2019-05-12 MI vs CSK)
    if base == "1181768.json":
        held_out += 1
        continue

    with open(fp, encoding="utf-8") as f:
        data = json.load(f)

    info = data.get("info", {})
    dates = info.get("dates", [])
    if not dates:
        continue
    year = int(dates[0][:4])
    if dates[0] == "2019-05-12" and set(info.get("teams", [])) == {"Mumbai Indians", "Chennai Super Kings"}:
        held_out += 1
        continue

    innings = data.get("innings", [])
    if len(innings) < 2:
        continue

    # Skip super overs or non-standard 2nd innings without target
    inn1 = innings[0]
    inn2 = innings[1]
    if inn2.get("super_over"):
        continue

    # Compute 1st innings total -> target = total + 1 (or use inn2['target']['runs'])
    target_obj = inn2.get("target")
    if target_obj and "runs" in target_obj:
        target = int(target_obj["runs"])
    else:
        t1 = sum(dl["runs"]["total"] for ov in inn1["overs"] for dl in ov["deliveries"])
        target = t1 + 1

    if target <= 0:
        continue

    matches_used += 1
    runs_scored = 0
    wickets_lost = 0
    legal_balls = 0

    for ov in inn2.get("overs", []):
        over_num = ov["over"]
        if over_num >= 20:
            continue
        for dl in ov["deliveries"]:
            ex = dl.get("extras", {})
            is_legal = ("wides" not in ex) and ("noballs" not in ex)
            dl_runs = dl["runs"]["total"]
            bat_runs = dl["runs"]["batter"]
            has_wkt = "wickets" in dl and len(dl["wickets"]) > 0

            if is_legal:
                balls_left = 120 - legal_balls
                runs_needed = max(0, target - runs_scored)
                crr = (runs_scored / legal_balls) * 6.0 if legal_balls > 0 else 7.5
                rrr = (runs_needed / balls_left) * 6.0 if balls_left > 0 else 36.0
                crr = min(20.0, max(0.0, crr))
                rrr = min(36.0, max(0.0, rrr))

                if has_wkt:
                    label = "W"
                else:
                    r_class = bat_runs if bat_runs in (0, 1, 2, 3, 4, 6) else (4 if bat_runs == 5 else 6)
                    label = str(r_class)

                rows.append({
                    "year": year,
                    "over_frac": round(legal_balls / 120.0, 5),
                    "wkts_frac": round(wickets_lost / 10.0, 4),
                    "crr": round(crr, 4),
                    "rrr": round(rrr, 4),
                    "is_pp": 1 if over_num < 6 else 0,
                    "is_death": 1 if over_num >= 15 else 0,
                    "label": label,
                })
                legal_balls += 1

            runs_scored += dl_runs
            if has_wkt:
                wickets_lost += len(dl["wickets"])

fieldnames = ["year", "over_frac", "wkts_frac", "crr", "rrr", "is_pp", "is_death", "label"]
with open("balls.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(rows)

print(f"Matches processed: {matches_used}, Held-out final files skipped: {held_out}")
print(f"Wrote {len(rows)} legal 2nd-innings chase balls to balls.csv")
