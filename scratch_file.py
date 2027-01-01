# Used for temporary tests throughout

import pandas as pd
from src.analysis import prepare, usage_vs_efficiency, correlations

master = pd.read_csv("Data/Processed/master.csv")
df = prepare(master)

usage_vs_efficiency(df, save_path="visualizations/usage_vs_rel_ts.png")

overall, by_season = correlations(df)
print("Overall r:", round(overall, 3))
print(by_season.round(3))

# Investigating 2021 to 2022 Drop
# Potentially occured due rule changes cracking down on 'unnatural shooting motions.'

# FT Rate
g = master.groupby("Season")[["FTA", "FGA"]].sum()
print((g["FTA"] / g["FGA"]).round(3))

# Trae Young Efficiency Check
print(df[df["Player"] == "Trae Young"][["Season", "USG%", "rel_ts"]])