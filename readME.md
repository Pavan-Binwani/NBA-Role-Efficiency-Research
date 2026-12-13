# NBA Role & Efficiency Research

## Research Question
Do players who are efficient on a small number of shots stay efficient when they take on a bigger role?

This project looks at how usage (how much of a team's possessions a player uses) relates to scoring efficiency (True Shooting %), and tracks the same players from one season to the next to see what happens to their efficiency when their role grows.

## Data
All data comes from [Basketball Reference](https://www.basketball-reference.com/), downloaded in December 2026 as CSV exports. It covers 10 regular seasons, 2016-17 through 2025-26.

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

The result is `Data/Processed/master.csv`, with 5,492 player-seasons and 74 columns. It includes every player, including low-minute ones, so minimum games or minutes filters are applied in the analysis step.

## Project Structure
```
Data/
  raw/          original CSVs (advanced, shooting, totals)
  Processed/    master.csv
Notebooks/      data collection, exploratory analysis, statistical analysis
src/            data_processing.py (loading, cleaning, merging), analysis.py
visualizations/ saved charts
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

## Status
- Done: data collection and merging for Advanced, Shooting, and Totals (2017-2026).
- Next: usage vs TS% analysis across seasons, following players year to year, and comparing guards with bigs.
- Planned: Play-by-Play position data and salary data.