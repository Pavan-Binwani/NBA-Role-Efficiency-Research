# Used for temporary tests throughout

import pandas as pd
from src.analysis import prepare, usage_vs_efficiency, correlations, build_pairs

master = pd.read_csv("Data/Processed/master.csv")

pairs = build_pairs(master)
print(pairs.shape)
print(pairs.groupby("Season").size())          # one count per season transition (9 of them)
print(pairs[["delta_usg", "delta_rel_ts"]].describe())
print(pairs[pairs["Player"] == "Kevin Durant"][["Season", "USG%", "USG%_next", "delta_usg", "delta_rel_ts"]])