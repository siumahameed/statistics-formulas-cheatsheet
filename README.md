# Statistics Formulas, Assumptions & APA 7th Cheat Sheet

A quick-reference cheat sheet of common statistical tests, formulas, assumption checks, Excel/R/Python equivalents, and interactive calculators for students, researchers, and data analysts.

---

## 1. Choosing the Right Statistical Test

| Goal | Parametric (Normal) | Non-Parametric | Interactive Tool |
| --- | --- | --- | --- |
| Compare 1 sample mean vs. known value | One-Sample *t*-test | Wilcoxon Signed-Rank | [One-Sample t-Test](https://datatistics.app/calculators/one-sample-t-test) |
| Compare 2 independent groups | Independent *t*-test / Welch's *t*-test | Mann-Whitney *U* | [Independent t-Test](https://datatistics.app/calculators/independent-t-test) · [Welch's t-Test](https://datatistics.app/calculators/welch-t-test) · [Mann-Whitney U](https://datatistics.app/calculators/mann-whitney-u) |
| Compare 2 paired/repeated measurements | Paired *t*-test | Wilcoxon Signed-Rank | [Paired t-Test](https://datatistics.app/calculators/paired-t-test) · [Wilcoxon Signed-Rank](https://datatistics.app/calculators/wilcoxon-signed-rank) |
| Compare 3+ independent groups | One-Way ANOVA | Kruskal-Wallis *H* | [One-Way ANOVA](https://datatistics.app/calculators/one-way-anova) · [Kruskal-Wallis](https://datatistics.app/calculators/kruskal-wallis) |
| Test association between categorical variables | Chi-Square ($\chi^2$) Independence | Fisher's Exact Test | [Chi-Square Independence](https://datatistics.app/calculators/chi-square-independence) · [Fisher's Exact](https://datatistics.app/calculators/fisher-exact-test) |
| Not sure which test fits your data? | — | — | [Statistical Test Selector](https://datatistics.app/calculators/test-selector) |

---

## 2. Core Formulas & Quick Snippets

### Standard Deviation & Z-Score
- **Sample Standard Deviation:** $s = \sqrt{\frac{\sum (x_i - \bar{x})^2}{n - 1}}$
- **Z-Score:** $z = \frac{x - \mu}{\sigma}$
- **Excel:** `=STDEV.S(A1:A30)` · `=STANDARDIZE(x, mean, sd)`
- **R:** `sd(x)` · `scale(x)`
- **Interactive:** [Standard Deviation Calculator](https://datatistics.app/calculators/standard-deviation) · [Z-Score Calculator](https://datatistics.app/calculators/z-score)

### Confidence Interval (Mean)
- **Formula (unknown $\sigma$):** $\bar{x} \pm t_{\alpha/2,\, df} \cdot \frac{s}{\sqrt{n}}$
- **Excel:** `=CONFIDENCE.T(0.05, STDEV.S(A1:A30), COUNT(A1:A30))`
- **R:** `t.test(x)$conf.int`
- **Interactive:** [Confidence Interval Calculator](https://datatistics.app/calculators/confidence-interval)

### P-Value & Effect Size
- **Cohen's *d* (Independent groups):** $d = \frac{\bar{x}_1 - \bar{x}_2}{s_{\text{pooled}}}$
- **Guidelines:** Small $\approx 0.2$, Medium $\approx 0.5$, Large $\approx 0.8$
- **Interactive:** [P-Value Calculator](https://datatistics.app/calculators/p-value) · [Effect Size Calculator](https://datatistics.app/calculators/effect-size)

### Sample Size & Statistical Power
- Plan sample size before data collection using expected effect size, $\alpha = 0.05$, and target power ($1 - \beta \ge 0.80$).
- **Interactive:** [Sample Size Calculator](https://datatistics.app/calculators/sample-size) · [Power Analysis Calculator](https://datatistics.app/calculators/power-analysis)

### Correlation, Regression & Risk
- **Pearson *r* & Linear Regression ($y = b_0 + b_1 x$):** [Correlation Calculator](https://datatistics.app/calculators/correlation) · [Linear Regression](https://datatistics.app/calculators/regression) · [R-Squared ($R^2$)](https://datatistics.app/calculators/r-squared)
- **Durbin-Watson (Autocorrelation):** [Durbin-Watson Calculator](https://datatistics.app/calculators/durbin-watson)
- **Categorical & Epidemiology:** [Chi-Square Goodness of Fit](https://datatistics.app/calculators/chi-square-goodness-of-fit) · [Odds Ratio](https://datatistics.app/calculators/odds-ratio)

---

## 3. Distribution Reference Tables

- [Z-Table (Standard Normal Distribution)](https://datatistics.app/learn/z-table)
- [t-Table (Student's t Distribution)](https://datatistics.app/learn/t-table)
- [Chi-Square ($\chi^2$) Table](https://datatistics.app/learn/chi-square-table)
- [F-Table (ANOVA / Variance Ratio)](https://datatistics.app/learn/f-table)

---

## 4. Data Cleaning & Reporting

Before running any test, check for missing values, duplicate rows, and outliers:
- **Browser-based CSV/Excel cleaning:** [Online Data Cleaning Tool](https://datatistics.app/clean-data)
- **Instant CSV exploratory analysis:** [Analyze CSV Online](https://datatistics.app/analyze-csv-online)
- **APA 7th Edition Templates:** See [apa7-reporting-templates.md](./apa7-reporting-templates.md)

---

## License

MIT
