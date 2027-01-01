import pandas as pd
import matplotlib.pyplot as plt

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

def usage_vs_efficiency(df, save_path=None):
    x = df["USG%"]
    y = df["rel_ts"] * 100  # percentage points off league average

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(x, y, alpha=0.3, s=15)
    ax.axhline(0, color="gray", linewidth=1)
    ax.set_xlabel("Usage rate (USG%)")
    ax.set_ylabel("TS% vs. league average (percentage points)")
    ax.set_title("Usage vs. relative efficiency, 2017-2026 (300+ TS attempts)")
    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
    return fig

def correlations(df):
    overall = df["USG%"].corr(df["rel_ts"])
    by_season = df.groupby("Season").apply(lambda g: g["USG%"].corr(g["rel_ts"]))
    return overall, by_season

def build_pairs(master, min_tsa=min_ts_attempts):
    df = prepare(master, min_tsa)
    keep = ["Player-additional", "Season", "USG%", "rel_ts", "TSA", "Pos"]

    this_year = df[keep + ["Player"]]
    next_year = df[keep].copy()
    next_year["Season"] = next_year["Season"] - 1   # lines season t+1 up with season t

    pairs = this_year.merge(next_year, on=["Player-additional", "Season"],
                            suffixes=("", "_next"))
    pairs["delta_usg"] = pairs["USG%_next"] - pairs["USG%"]
    pairs["delta_rel_ts"] = (pairs["rel_ts_next"] - pairs["rel_ts"]) * 100
    return pairs

def regression_to_mean_plot(pairs, save_path=None):
    x = pairs["rel_ts"] * 100
    y = pairs["delta_rel_ts"]

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(x, y, alpha=0.3, s=15)
    ax.axhline(0, color="gray", linewidth=1)
    ax.set_xlabel("Efficiency this season (points vs. league TS%)")
    ax.set_ylabel("Change in efficiency next season")
    ax.set_title("Regression to the mean: efficient seasons are followed by drops")
    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
    return fig