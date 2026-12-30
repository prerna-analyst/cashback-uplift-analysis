# Who should get cashback? A profit-aware uplift analysis

**Result:** on customers the model had not seen, offering only "Persuadables" used half the offers
and had a higher *estimated* profit (744) than offering everyone (217).
Both 95% ranges include zero, so this is not yet proven.

**Dashboard:** PASTE_YOUR_TABLEAU_PUBLIC_LINK_HERE

## Important: this is a simulation
The data is the Hillstrom MineThatData **e-mail** test (64,000 customers, 2008).
The women's e-mail is treated as a stand-in for a cashback offer. The 30% margin and 5% cashback are assumptions.
The men's e-mail performed better overall; the women's e-mail was chosen for the targeting study.

## Question
Which customers should get an offer, so that it adds profit instead of rewarding people who would have acted anyway?

## Method
1. **SQL (PostgreSQL):** row checks, group sizes, balance between groups, baseline metrics.
2. **A/B test (SciPy):** chi-square test for buying, Welch t-test for spend.
3. **Uplift model (scikit-learn):** two logistic regressions (with and without the offer), trained on half
   the data and checked on the other half. The model predicts website visits.
4. **Profit:** 0.30 x extra spend - 0.05 x spend of offered customers, with bootstrap ranges.
5. **Tableau:** dashboard with campaign effect, segments, profit by rule and Qini curve.

## Findings
- Groups were similar before the e-mail (recency, past spend, share of new customers).
- Buying rate rose from 0.57% to 0.88% (p = 0.0002). Spend per customer also rose (p = 0.001).
- Visit rate for Persuadables rose from 10.4% to 17.9%; for Sure Things from 15.6% to 16.5%.
- Targeting the top half by model score gave about 400 extra visits, against about 250 by random choice.

| Rule | Offers | Estimated extra profit | 95% range |
| --- | --- | --- | --- |
| Offer everyone | 21,347 | 217 | -1,992 to 2,312 |
| Persuadables only | 10,674 | 744 | -592 to 2,117 |

## Limits
- One train/test split; a different split could change the numbers.
- Segments are model estimates. Persuadables are the upper half of predicted uplift.
- No clear evidence of customers being put off by the offer.
- Purchases are rare, so the model uses visits while profit uses spend.
- Old e-mail data, not real cashback data.

## Run it
Download the Hillstrom CSV, save it as `hillstrom.csv` in this folder, then:

    pip install pandas numpy scipy scikit-learn
    python test.py
    python model.py
    python profit.py
    python prepare.py

`checks.sql` holds the SQL checks (import the CSV into a table named `campaign` first).
