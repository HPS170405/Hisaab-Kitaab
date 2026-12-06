import json

with open("ipl_json/1181768.json", encoding="utf-8") as f:
    data = json.load(f)

inn = data["innings"][1]
assert inn["team"] == "Chennai Super Kings"

CODE_MAP = {
    "F du Plessis": "fdp",
    "SR Watson": "wat",
    "SK Raina": "rai",
    "AT Rayudu": "ray",
    "MS Dhoni": "dho",
    "DJ Bravo": "bra",
    "RA Jadeja": "jad",
    "SN Thakur": "tha",
    "DL Chahar": "dch",
    "Harbhajan Singh": "harb",
    "Imran Tahir": "tah",
    "MJ McClenaghan": "mcc",
    "KH Pandya": "kpa",
    "SL Malinga": "mal",
    "JJ Bumrah": "bum",
    "RD Chahar": "rch",
    "HH Pandya": "har",
    "Q de Kock": "qdk",
}

balls = []
pending_extra_runs = 0
legal_count = 0
total_runs = 0
total_wkts = 0

for ov in inn["overs"]:
    over_num = ov["over"]
    for dl in ov["deliveries"]:
        ex = dl.get("extras", {})
        is_wide = "wides" in ex
        is_noball = "noballs" in ex
        runs_info = dl["runs"]
        total_runs += runs_info["total"]

        if is_wide or is_noball:
            # Keep wides and no-balls as extra runs folded onto the next legal ball
            # (or previous if last ball, though there are none on last ball)
            pending_extra_runs += runs_info["total"]
            continue

        legal_count += 1
        bat_runs = runs_info["batter"]
        bye_runs = ex.get("byes", 0) + ex.get("legbyes", 0)
        extra_runs = bye_runs + pending_extra_runs
        wides_nb_folded = pending_extra_runs
        pending_extra_runs = 0

        w_list = dl.get("wickets", [])
        wicket = len(w_list) > 0
        dismissed = None
        how = None
        is_run_out = False
        if wicket:
            total_wkts += 1
            w0 = w_list[0]
            dismissed = CODE_MAP[w0["player_out"]]
            how = w0["kind"]
            is_run_out = how == "run out"

        balls.append({
            "ballNum": legal_count,
            "over": over_num,
            "batter": CODE_MAP[dl["batter"]],
            "nonStriker": CODE_MAP[dl["non_striker"]],
            "bowler": CODE_MAP[dl["bowler"]],
            "batRuns": bat_runs,
            "extras": extra_runs,
            "byes": bye_runs,
            "foldedExtras": wides_nb_folded,
            "totalRuns": bat_runs + extra_runs,
            "wicket": wicket,
            "dismissed": dismissed,
            "how": how,
            "isRunOut": is_run_out,
        })

if pending_extra_runs > 0 and balls:
    balls[-1]["extras"] += pending_extra_runs
    balls[-1]["foldedExtras"] += pending_extra_runs
    balls[-1]["totalRuns"] += pending_extra_runs

check_runs = sum(b["totalRuns"] for b in balls)
check_wkts = sum(1 for b in balls if b["wicket"])
print(f"Legal balls: {len(balls)}, Total runs: {check_runs}, Wickets: {check_wkts}")
print("Last ball:", balls[-1])
assert len(balls) == 120
assert check_runs == 148
assert check_wkts == 7
assert balls[-1]["wicket"] is True

with open("match_2019_final.json", "w", encoding="utf-8") as f:
    json.dump(balls, f, indent=2)
print("Saved match_2019_final.json successfully.")
