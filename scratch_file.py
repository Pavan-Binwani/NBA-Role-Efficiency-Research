# Used for temporary tests throughout

import pandas as pd
from src.analysis import prepare

master = pd.read_csv("Data/Processed/master.csv")
df = prepare(master)

print(df.groupby("Season")["league_ts"].first())   # should rise from ~.55 to ~.58
print(df.groupby("Season").size())                  # players left per season
print(df["rel_ts"].describe())
df["rel_ts_fix"]