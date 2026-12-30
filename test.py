import pandas as pd
from scipy import stats

df = pd.read_csv("hillstrom.csv")
print("Rows loaded:", len(df))

offer = df[df["segment"] == "Womens E-Mail"]
control = df[df["segment"] == "No E-Mail"]

print("Offer buy rate:", offer["conversion"].mean())
print("Control buy rate:", control["conversion"].mean())

table = [
    [offer["conversion"].sum(), (offer["conversion"] == 0).sum()],
    [control["conversion"].sum(), (control["conversion"] == 0).sum()],
]
print("p-value for buying:", stats.chi2_contingency(table, correction=False)[1])
print("p-value for spend:",
      stats.ttest_ind(offer["spend"], control["spend"], equal_var=False).pvalue)