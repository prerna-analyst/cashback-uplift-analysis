import pandas as pd
import numpy as np

# Part A: campaign results with 95% confidence intervals
df = pd.read_csv("hillstrom.csv")
rows = []
for segment, name in [("Womens E-Mail", "Offer"), ("No E-Mail", "Control")]:
    group = df[df["segment"] == segment]
    metrics = {
        "Conversion rate": group["conversion"],
        "Average order value": group.loc[group["conversion"] == 1, "spend"],
    }
    for metric, x in metrics.items():
        margin = 1.96 * x.std() / np.sqrt(len(x))
        rows.append([metric, name, x.mean(), x.mean() - margin, x.mean() + margin])
ab = pd.DataFrame(rows, columns=["metric", "group", "value", "ci_low", "ci_high"])
ab.to_csv("ab_summary.csv", index=False)

# Part B: Qini curve (target customers from highest to lowest uplift)
s = pd.read_csv("scored_simple.csv").sort_values("uplift", ascending=False)
offered = s["offer"].cumsum()
not_offered = (1 - s["offer"]).cumsum()
visits_offer = (s["visit"] * s["offer"]).cumsum()
visits_control = (s["visit"] * (1 - s["offer"])).cumsum()
gain = visits_offer - visits_control * offered / not_offered.replace(0, np.nan)
gain = gain.fillna(0).to_numpy()

share = np.arange(1, len(s) + 1) / len(s)
step = slice(99, None, 100)  # keep every 100th point
model = pd.DataFrame({"share_targeted": share[step], "line": "Model",
                      "extra_visits": gain[step]})
random = pd.DataFrame({"share_targeted": share[step], "line": "Random",
                       "extra_visits": share[step] * gain[-1]})
pd.concat([model, random]).to_csv("qini.csv", index=False)
print("Saved ab_summary.csv and qini.csv")
