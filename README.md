# Fantasy_hockey_projection_ESPN
This repo contains script to scrape fantasy hockey data from your league (if public) and projections available player performance over the upcoming14 days
based on games on the schedule and average point production. Note that I am not affiliated with ESPN or this API and it is an unofficial ESPN API.

## Value Proposition

Make roster decisions with your own league's numbers. This Python project pulls data from your ESPN Fantasy Hockey league and combines it with the NHL schedule to project skaters' fantasy points over the
next 1–2 weeks, so you can compare available players by expected output and games played, then export the list to CSV.

## Quick Start

**You need:** Python 3, a public ESPN league, and a 14-day NHL schedule file (see step 2).

1. Download the repo, open a terminal in its folder and install the packages:

   ```bash
   pip install pandas requests
   ```

2. Add `team_games_next14.csv` to the same folder. The script that builds it (`nhl_schedule.py`) is not in this repo yet, so create the file with one row per NHL team:

   ```csv
   team,games_next14
   BOS,7
   TOR,6
   ```

3. In `espn_settings`, set your league ID (the `leagueId` number in your league page's URL). Change `season` and both `TARGET_SEASON` lines if you're not using 2027.

   ```python
   league_id = 123456789
   ```

4. Pull your league data:

   ```bash
   python espn_settings
   ```

   This saves `available_skaters_YYYY-MM-DD.csv` and `stat_validation_YYYY-MM-DD.csv`.

5. In `fantasy_projections.py`, set the folder and change the player filename to the one from step 4:

   ```python
   folder = Path(".")
   players = pd.read_csv(folder / "available_skaters_YYYY-MM-DD.csv")
   ```

6. Run the projection:

   ```bash
   python fantasy_projections.py
   ```

   The top 15 players print to the terminal, and the full ranked list is saved to `projections.csv`.

**Limits:** skaters only by default, up to 500 available players before goalies are filtered out. Projections use points per game and games scheduled; they don't account for injuries, line changes or opponent strength.
