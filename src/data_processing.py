import pandas as pd
from pathlib import Path

# Loading Data

RAW = Path("Data/raw")
TEXT_COLS = ["Player", "Team", "Pos", "Awards", "Player-additional"]

SHOOTING_COLS = (
    ["Rk", "Player", "Age", "Team", "Pos", "G", "GS", "MP", "FG%", "avg_dist"]
    + [f"pct_fga_{z}" for z in ["2P", "0_3", "3_10", "10_16", "16_3P", "3P"]]
    + [f"fg_{z}" for z in ["2P", "0_3", "3_10", "10_16", "16_3P", "3P"]]
    + ["ast_2P", "ast_3P", "dunk_pct_fga", "dunks",
       "corner3_pct_3PA", "corner3_pct", "halfcourt_att", "halfcourt_made",
       "Awards", "Player-additional"]
)

def load_table(table, season):
    path = RAW / table / f"{table}_{season}.csv"
    if table == "shooting":
        df = pd.read_csv(path, header=1)
        df.columns = SHOOTING_COLS
    else:
        df = pd.read_csv(path)
    df = df[df["Player"] != "Player"].dropna(subset=["Player"])
    for col in df.columns:
        if col not in TEXT_COLS:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    df["Season"] = season
    return df

def dedupe_traded(df):
    is_combined = df["Team"].str.match(r"^(\dTM|TOT)$", na=False)
    traded_ids = set(df.loc[is_combined, "Player-additional"])
    keep = is_combined | ~df["Player-additional"].isin(traded_ids)
    return df[keep]

# Stack Seasons and Merge Tables

SEASONS = range(2017, 2027)
KEY = ["Player-additional", "Season"]
IDENTITY = ["Rk", "Player", "Age", "Team", "Pos", "G", "GS", "MP", "Awards"]

def load_all(table, seasons=SEASONS):
    frames = []
    for s in seasons:
        df = dedupe_traded(load_table(table, s))
        df = df.loc[:, ~df.columns.str.startswith("Unnamed")]  # blank spacer columns
        frames.append(df)
    return pd.concat(frames, ignore_index=True)

def build_master(seasons=SEASONS):
    totals = load_all("totals", seasons).drop(columns=["Rk"])
    advanced = load_all("advanced", seasons).drop(columns=IDENTITY)
    shooting = load_all("shooting", seasons).drop(columns=IDENTITY + ["FG%"])

    master = totals.merge(advanced, on=KEY, how="inner", validate="one_to_one")
    master = master.merge(shooting, on=KEY, how="inner", validate="one_to_one")
    return master