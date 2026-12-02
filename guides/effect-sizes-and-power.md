# Effect Sizes, Sample Size & Statistical Power

Reporting *p*-values alone is incomplete under APA 7th and modern journal standards. Always pair significance tests with **effect sizes** and **95% confidence intervals**.

---

## 1. Mean Difference Effect Sizes

### Cohen's *d* (Independent Groups)
$$d = \frac{\bar{x}_1 - \bar{x}_2}{s_{\text{pooled}}}, \quad s_{\text{pooled}} = \sqrt{\frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2}}$$

### Hedges' *g* (Small-Sample Bias Correction)
For $n < 20$ per group, multiply Cohen's *d* by the correction factor $J$:
$$g = d \times \left(1 - \frac{3}{4(n_1 + n_2) - 9}\right)$$

- Compute Cohen's *d*, Hedges' *g*, and Glass's $\Delta$: [Effect Size Calculator](https://datatistics.app/calculators/effect-size)

---

## 2. ANOVA & Categorical Effect Sizes

- **Eta-Squared ($\eta^2$):** $\eta^2 = \frac{SS_{\text{between}}}{SS_{\text{total}}}$ (proportion of total variance explained).
- **Cramér's *V*:** $V = \sqrt{\frac{\chi^2}{N \cdot \min(r - 1,\, c - 1)}}$ (strength of association in contingency tables).
- **Odds Ratio (OR):** $\text{OR} = \frac{a \cdot d}{b \cdot c}$ for a $2 \times 2$ table.
  - Calculators: [Chi-Square Independence](https://datatistics.app/calculators/chi-square-independence) · [Odds Ratio](https://datatistics.app/calculators/odds-ratio) · [Relative Risk](https://datatistics.app/calculators/relative-risk)

---

## 3. Sample Size & Power Planning

Four quantities are mathematically linked—knowing any three determines the fourth:
1. **Significance level ($\alpha$):** Typically `0.05` (two-tailed).
2. **Statistical power ($1 - \beta$):** Typically `0.80` (80% chance of detecting a true effect) or `0.90`.
3. **Expected effect size:** From pilot data, prior literature, or minimum practically important difference.
4. **Sample size ($n$):** Number of observations per group.

**Quick two-group normal approximation (equal $n$ per group, $\alpha = 0.05$, power $= 0.80$):**
$$n \approx \frac{16}{d^2}$$
- Small effect ($d = 0.2$): $\approx 400$ per group
- Medium effect ($d = 0.5$): $\approx 64$ per group
- Large effect ($d = 0.8$): $\approx 25$ per group

Compute exact sample sizes and power curves: [Sample Size Calculator](https://datatistics.app/calculators/sample-size) · [Power Analysis Calculator](https://datatistics.app/calculators/power-analysis)
