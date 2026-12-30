import pandas as pd
import numpy as np

df = pd.read_csv("scored_simple.csv")

MARGIN = 0.30    # assumed: we earn 30% of each sale
CASHBACK = 0.05  # assumed: we give back 5% of each sale

# Extra profit if we give the offer to this group of customers
def extra_profit(group):
    spend_offer = group.loc[group["offer"] == 1, "spend"].mean()
    spend_control = group.loc[group["offer"] == 0, "spend"].mean()
    per_customer = MARGIN * (spend_offer - spend_control) - CASHBACK * spend_offer
    return per_customer * len(group)

rules = {
    "Offer everyone": df,
    "Offer Persuadables only": df[df["behaviour"] == "Persuadable"],
}

rows = []
rng = np.random.default_rng(42)
for name, group in rules.items():
    # Repeat on 1000 random resamples to see how unsure the number is
    tries = [extra_profit(group.sample(len(group), replace=True, random_state=rng))
             for _ in range(1000)]
    low, high = np.percentile(tries, [2.5, 97.5])
    rows.append([name, len(group), extra_profit(group), low, high])

summary = pd.DataFrame(rows, columns=["policy", "customers", "extra_profit",
                                      "ci_low", "ci_high"])
summary["profit_per_offer"] = summary["extra_profit"] / summary["customers"]
print(summary.round(3).to_string(index=False))
summary.to_csv("policy_summary.csv", index=False)
print("Saved policy_summary.csv")