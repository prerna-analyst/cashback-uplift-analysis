import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# 1. Read data and keep two groups
df = pd.read_csv("hillstrom.csv")
df = df[df["segment"].isin(["Womens E-Mail", "No E-Mail"])].copy()
df["offer"] = (df["segment"] == "Womens E-Mail").astype(int)

# 2. Turn text columns into numbers
X = pd.get_dummies(df[["recency", "history", "mens", "womens",
                       "newbie", "zip_code", "channel"]], dtype=int)

# 3. Split: half to learn, half to check
train, test = train_test_split(df.index, test_size=0.5, random_state=42)

# 4. Train one model for each group
def train_model(group):
    rows = train[df.loc[train, "offer"] == group]
    model = LogisticRegression(max_iter=5000)
    model.fit(X.loc[rows], df.loc[rows, "visit"])
    return model

model_offer = train_model(1)
model_control = train_model(0)

# 5. Predict both situations for customers the models have not seen
result = df.loc[test].copy()
result["p_offer"] = model_offer.predict_proba(X.loc[test])[:, 1]
result["p_control"] = model_control.predict_proba(X.loc[test])[:, 1]
result["uplift"] = result["p_offer"] - result["p_control"]

# 6. Name the four segments
high_uplift = result["uplift"] >= result["uplift"].median()
likely_anyway = result["p_control"] >= result["p_control"].median()
result["behaviour"] = np.select(
    [result["uplift"] < 0, high_uplift, likely_anyway],
    ["Sleeping Dog", "Persuadable", "Sure Thing"],
    default="Lost Cause")

# 7. Check with what really happened
print(result["behaviour"].value_counts())
table = result.groupby(["behaviour", "offer"])["visit"].mean().unstack()
table.columns = ["visit_without_offer", "visit_with_offer"]
table["real_uplift"] = table["visit_with_offer"] - table["visit_without_offer"]
print(table.round(3))

result.to_csv("scored_simple.csv", index=False)
print("Saved scored_simple.csv")