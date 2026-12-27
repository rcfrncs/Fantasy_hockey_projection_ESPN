# This script:
# 1) Loads the csv export from nhl_schedule.py and espn_settings.py
# 2) Maps team IDs
# 3) Merges the two files
# 4) Validates player row counts are unchanged and schedule values aren't unexpectedly missing
# 5) Projects fantasy points for the upcoming 1-2 weeks
# 6) Exports the list into a csv of available players

import pandas as pd
from pathlib import Path

folder = Path(r"C:\Users\efran\Desktop\Data")
schedule = pd.read_csv(folder / "team_games_next14.csv")
players = pd.read_csv(folder / "available_skaters_2026-11-24.csv")

team_id_map = {
    "ANA": 25, "BOS": 1, "BUF": 2, "CAR": 7, "CBJ": 29,
    "CGY": 3, "CHI": 4, "COL": 17, "DAL": 9, "DET": 5, "EDM": 6,
    "FLA": 26, "LAK": 8, "MIN": 30, "MTL": 10, "NJD": 11, "NSH": 27,
    "NYI": 12, "NYR": 13, "OTT": 14, "PHI": 15, "PIT": 16, "SEA": 124292,
    "SJS": 18, "STL": 19, "TBL": 20, "TOR": 21, "UTA": 129764, "VAN": 22, "VGK": 37,
    "WPG": 28, "WSH": 23
}

# 1) Map IDs on BOTH files
schedule["team_id"] = schedule["team"].map(team_id_map)
players["team_id"] = players["team_abbr"].map(team_id_map)   # swap "team" if your column is named differently

# 2) Check for unmapped teams
print("Unmapped schedule teams:", schedule.loc[schedule["team_id"].isna(), "team"].unique())
print("Unmapped player teams:", players.loc[players["team_id"].isna(), "team_abbr"].unique())

players = players.drop(columns=["games_next14"], errors="ignore")

# 3) Merge
merged = players.merge(
    schedule[["team_id", "games_next14"]],
    on="team_id",
    how="left",
    validate="m:1",
)

# 4) Validate
assert len(merged) == len(players), "Player row count changed"
print(merged.columns.tolist())
print("Missing games_next14:", merged["games_next14"].isna().sum())

# 5) Project
merged["proj_pts"] = (merged["pts_per_game"] * merged["games_next14"]).round(1)

# 6) Export
cols = ["name", "team_abbr", "position_id", "pct_owned",
        "pts_per_game", "games_next14", "proj_pts"]
out = merged.sort_values("proj_pts", ascending=False)[cols]
out.to_csv(folder / "projections.csv", index=False)
print(out.head(15))