# Used for temporary tests throughout

import pandas as pd
from src.analysis import prepare, usage_vs_efficiency, correlations

master = pd.read_csv("Data/Processed/master.csv")
df = prepare(master)

usage_vs_efficiency(df, save_path="visualizations/usage_vs_rel_ts.png")

overall, by_season = correlations(df)
print("Overall r:", round(overall, 3))
print(by_season.round(3))

print(df.nlargest(5, "rel_ts")[["Player", "Season", "USG%", "rel_ts"]])