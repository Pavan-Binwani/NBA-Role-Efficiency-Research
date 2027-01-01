# NBA Role & Efficiency Research

## Research Question
Do players who are efficient on a small number of shots stay efficient when they take on a bigger role?

This project looks at how usage (the share of a team's possessions a player uses) relates to scoring efficiency (True Shooting %), and tracks the same players from one season to the next to see what happens to their efficiency when their role grows.

## Data
All data comes from [Basketball Reference](https://www.basketball-reference.com/), downloaded in December 2026 as CSV exports. It covers 10 regular seasons, 2016-17 through 2025-26. Seasons are labeled by the year they end (for example, 2026 is 2025-26).

| Table | What it includes |
|---|---|
| Advanced | USG%, TS%, 3PAr, FTr, AST%, TOV%, BPM |
| Shooting | Share of shots and FG% by distance, % of shots assisted, dunks, corner 3s |
| Totals | G, MP, PTS, FGA, FTA (season totals, which avoid per-game rounding) |

The raw files are in `Data/raw/`, one CSV per table per season.

## How the Data Was Processed
- One row per player per season.
- Players traded mid-season appear in Basketball Reference as a combined row plus one row per team. I kept only the combined row.
- The three tables were merged on Basketball Reference's player ID and season, since player names can collide.
- Blank shooting values (for example, corner 3 % for a player who never took one) are left empty, not set to 0, because "never attempted" is different from "shot 0%".
- Check: TS% calculated from Totals (`PTS / (2 * (FGA + 0.44 * FTA))`) matches Basketball Reference's TS% for every player-season.

The result is `Data/Processed/master.csv`, with 5,492 player-seasons and 74 columns. It includes every player, including low-minute ones. Filters are applied in the analysis step.

## Analysis Methods

### Sample and efficiency measure
- **Minimum attempts:** only players with at least 300 true shooting attempts in a season (`TSA = FGA + 0.44 * FTA`) are included, because TS% is unreliable on small samples.
- **Relative efficiency (`rel_ts`):** each player's TS% minus the league TS% for that season. League TS% is calculated from all players before the filter is applied (`total PTS / (2 * total TSA)`). This adjusts for the league-wide rise in efficiency over the ten seasons.
- The 2019-20 and 2020-21 seasons were shortened, so the 300-attempt cutoff is slightly stricter for them.

### Season pairs
To follow players over time, each player's season *t* is matched with his season *t+1*, using player ID. This gives the change in usage (`delta_usg`) and the change in relative efficiency (`delta_rel_ts`, in percentage points). Pairs require 300+ attempts in **both** seasons, so players who retired, missed most of a season, or fell out of the rotation are excluded. This is a limitation, and it may bias the results. The sample has 1,932 player-season pairs across nine season transitions (2017-18 through 2025-26).

### Regression to the mean
Players with very efficient seasons tend to decline the next year even if their role doesn't change, partly because luck evens out. Because of this, players whose usage went up can't be compared to the league as a whole. They have to be compared to similar players whose usage stayed about the same (see "Next" below).

## Results So Far
- **Usage vs. relative efficiency (all seasons):** overall r = -0.029, essentially no linear relationship across players. The players with the highest relative efficiency are mostly low-usage centers who score mainly on dunks and layups.
- **Regression to the mean:** across 1,932 player-season pairs, efficiency this season is clearly negatively related to the change in efficiency next season (r = -0.441), confirming that efficient seasons are typically followed by a decline. The relationship is negative in every season transition.

Charts are saved in `visualizations/`.

## Project Structure
```
Data/
  raw/            original CSVs (advanced, shooting, totals)
  Processed/      master.csv
Notebooks/        data collection, exploratory analysis, statistical analysis
src/
  data_processing.py   loading, cleaning, merging (build_master)
  analysis.py          attempt filter, league adjustment, season pairs, plots
visualizations/   saved charts
```

## Setup
1. Clone the repo.
2. Create a virtual environment: `python -m venv .venv`
3. Activate it: `.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (Mac/Linux)
4. Install dependencies: `pip install -r requirements.txt`

To rebuild the merged dataset from the raw files:
```python
from src.data_processing import build_master
master = build_master()
master.to_csv("Data/Processed/master.csv", index=False)
```

Notebooks run from the `Notebooks/` folder, so they start with `sys.path.append("..")` and read files with `../` paths.

## Status
- Done: data collection and merging (2017-2026); attempt filter and league-adjusted efficiency; usage vs. efficiency across seasons; season-pair construction; regression-to-the-mean check.
- Next: define "role grew" and "role stayed" groups, compare them while matching on prior-year usage and efficiency, focus on players who were efficient on low usage, and split guards from bigs.
- Planned: Play-by-Play position data and salary data.