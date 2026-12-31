import pandas as pd

min_ts_attempts = 300

def prepare(master, min_tsa=min_ts_attempts):
    df = master.copy()
    df["TSA"] = df["FGA"] + 0.44 * df["FTA"]

    # League TS% per season, from ALL players (prior to filtering)
    sums = df.groupby("Season")[["PTS", "TSA"]].sum()
    league_ts = sums["PTS"] / (2 * sums["TSA"])
    df["league_ts"] = df["Season"].map(league_ts)

    # Efficiency relative to that season's league average
    df["rel_ts"] = df["TS%"] - df["league_ts"]

    # Drop low-volume players
    return df[df["TSA"] >= min_tsa].copy()