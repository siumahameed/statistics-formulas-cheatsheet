# Statistics Formulas, Assumptions & Data Analysis Reference

[![Statistics Cookbook CI](https://github.com/siumahameed/statistics-formulas-cheatsheet/actions/workflows/ci.yml/badge.svg)](https://github.com/siumahameed/statistics-formulas-cheatsheet/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![APA 7th](https://img.shields.io/badge/Reporting-APA%207th-green.svg)](./apa7-reporting-templates.md)
[![Python & R](https://img.shields.io/badge/Code-Python%20%7C%20R%20%7C%20Excel-orange.svg)](#-code-cookbooks)

A structured, practical reference for **hypothesis testing, statistical formulas, assumption diagnostics, effect sizes, data cleaning, and APA 7th edition reporting**—complete with **Python**, **R**, and **Excel** implementations plus interactive browser-based calculators.

---

## Table of Contents

- [Repository Structure](#-repository-structure)
- [1. Statistical Test Selection Matrix](#-1-statistical-test-selection-matrix)
- [2. Core Formulas & Code Equivalents](#-2-core-formulas--code-equivalents)
- [3. Effect Sizes & Power Benchmarks](#-3-effect-sizes--power-benchmarks)
- [4. Probability Distributions & Critical Value Tables](#-4-probability-distributions--critical-value-tables)
- [5. Data Cleaning & Pre-Analysis Workflow](#-5-data-cleaning--pre-analysis-workflow)
- [6. Code Cookbooks](#-code-cookbooks)

---

## 📁 Repository Structure

| File | Description |
| --- | --- |
| [`guides/hypothesis-testing-workflow.md`](./guides/hypothesis-testing-workflow.md) | Decision flowchart, normality/variance assumption checks, and non-parametric fallbacks |
| [`guides/effect-sizes-and-power.md`](./guides/effect-sizes-and-power.md) | Cohen's *d*, Hedges' *g*, $\eta^2$, Cramér's *V*, Odds Ratio, and sample size planning |
| [`guides/regression-and-correlation.md`](./guides/regression-and-correlation.md) | Pearson/Spearman correlation, OLS diagnostics, $R^2$, Durbin-Watson, and logistic regression |
| [`guides/data-cleaning-checklist.md`](./guides/data-cleaning-checklist.md) | Pre-analysis checklist for missing values, duplicates, outliers, and schema normalization |
| [`apa7-reporting-templates.md`](./apa7-reporting-templates.md) | Copy-ready APA 7th reporting templates with worked numerical examples |
| [`code/python_stats_cookbook.py`](./code/python_stats_cookbook.py) | Runnable Python (`scipy.stats` / `numpy`) examples for all core tests |
| [`code/stats_cli.py`](./code/stats_cli.py) | Interactive CSV CLI for descriptive stats, *t*-tests, Welch's *t*, Mann-Whitney *U*, and correlation |
| [`code/r_stats_cookbook.R`](./code/r_stats_cookbook.R) | Runnable base R examples for hypothesis tests, correlation, and regression |
| [`data/sample_experiment.csv`](./data/sample_experiment.csv) | Sample 20-subject experiment dataset (`group`, `pre_score`, `post_score`, `study_hours`, `passed`) |
| [`tests/test_stats_cookbook.py`](./tests/test_stats_cookbook.py) | Automated pytest verification for all statistical CLI calculations |

---

## 🧭 1. Statistical Test Selection Matrix

> **Rule of thumb:** Always check **normality** and **homogeneity of variance** before choosing a parametric test. If unsure, use the [Statistical Test Selector](https://datatistics.app/calculators/test-selector) or review the [Hypothesis Testing Workflow](./guides/hypothesis-testing-workflow.md).

| Research Question | Outcome Type | Parametric Test | Non-Parametric / Robust Alternative | Interactive Calculator |
| --- | --- | --- | --- | --- |
| Compare 1 sample vs. population benchmark $\mu_0$ | Continuous | One-Sample *t*-test | One-Sample Wilcoxon Signed-Rank | [One-Sample t-Test](https://datatistics.app/calculators/one-sample-t-test) |
| Compare 2 independent groups (equal variances) | Continuous | Independent *t*-test | Mann-Whitney *U* Test | [Independent t-Test](https://datatistics.app/calculators/independent-t-test) · [Mann-Whitney U](https://datatistics.app/calculators/mann-whitney-u) |
| Compare 2 independent groups (unequal variances) | Continuous | Welch's *t*-test | Mann-Whitney *U* Test | [Welch's t-Test](https://datatistics.app/calculators/welch-t-test) |
| Compare 2 paired / before-after measurements | Continuous | Paired *t*-test | Wilcoxon Signed-Rank Test | [Paired t-Test](https://datatistics.app/calculators/paired-t-test) · [Wilcoxon Signed-Rank](https://datatistics.app/calculators/wilcoxon-signed-rank) |
| Compare 3+ independent groups | Continuous | One-Way ANOVA | Kruskal-Wallis *H* Test | [One-Way ANOVA](https://datatistics.app/calculators/one-way-anova) · [Kruskal-Wallis](https://datatistics.app/calculators/kruskal-wallis) |
| Compare 3+ repeated measurements | Continuous | Repeated-Measures ANOVA | Friedman Test | [Repeated-Measures ANOVA](https://datatistics.app/calculators/repeated-measures-anova) |
| Measure linear/monotonic association (2 variables) | Continuous / Ordinal | Pearson's *r* | Spearman's $\rho$ | [Correlation Calculator](https://datatistics.app/calculators/correlation) |
| Predict continuous outcome from predictors | Continuous | Simple / Multiple OLS Regression | Quantile / Robust Regression | [Linear Regression](https://datatistics.app/calculators/regression) · [Multiple Regression](https://datatistics.app/calculators/multiple-regression) |
| Predict binary outcome (Yes/No, 1/0) | Binary | Logistic Regression | — | [Logistic Regression](https://datatistics.app/calculators/logistic-regression) |
| Test independence of 2 categorical variables | Categorical | Chi-Square ($\chi^2$) Independence | Fisher's Exact Test (small $n$) | [Chi-Square Independence](https://datatistics.app/calculators/chi-square-independence) · [Fisher's Exact](https://datatistics.app/calculators/fisher-exact-test) |
| Compare observed counts vs. expected proportions | Categorical | Chi-Square Goodness-of-Fit | Exact Multinomial / Binomial | [Chi-Square Goodness-of-Fit](https://datatistics.app/calculators/chi-square-goodness-of-fit) |

---

## 📐 2. Core Formulas & Code Equivalents

### Descriptive Statistics & Standardization
| Metric | Formula | Excel | R | Calculator |
| --- | --- | --- | --- | --- |
| Sample Mean | $\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i$ | `=AVERAGE(A1:A30)` | `mean(x)` | [Descriptive Statistics](https://datatistics.app/calculators/descriptive-statistics) |
| Sample Std. Dev. | $s = \sqrt{\frac{\sum (x_i - \bar{x})^2}{n - 1}}$ | `=STDEV.S(A1:A30)` | `sd(x)` | [Standard Deviation](https://datatistics.app/calculators/standard-deviation) |
| Z-Score | $z = \frac{x - \mu}{\sigma}$ | `=STANDARDIZE(x, mean, sd)` | `scale(x)` | [Z-Score](https://datatistics.app/calculators/z-score) |
| Confidence Interval | $\bar{x} \pm t_{\alpha/2,\, df} \cdot \frac{s}{\sqrt{n}}$ | `=CONFIDENCE.T(0.05, s, n)` | `t.test(x)$conf.int` | [Confidence Interval](https://datatistics.app/calculators/confidence-interval) |

### Hypothesis Testing & Significance
| Metric | Formula | R | Calculator |
| --- | --- | --- | --- |
| Independent *t* | $t = \frac{\bar{x}_1 - \bar{x}_2}{s_p\sqrt{\frac{1}{n_1}+\frac{1}{n_2}}}$ | `t.test(x, y, var.equal=TRUE)` | [Independent t-Test](https://datatistics.app/calculators/independent-t-test) |
| Welch's *t* | $t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}}}$ | `t.test(x, y)` | [Welch's t-Test](https://datatistics.app/calculators/welch-t-test) |
| Chi-Square ($\chi^2$) | $\chi^2 = \sum \frac{(O_i - E_i)^2}{E_i}$ | `chisq.test(table)` | [Chi-Square](https://datatistics.app/calculators/chi-square-independence) |
| P-Value Conversion | Tail area from $t, Z, \chi^2, F$ | `2 * pt(-abs(t), df)` | [P-Value Calculator](https://datatistics.app/calculators/p-value) |

---

## 🎯 3. Effect Sizes & Power Benchmarks

Statistical significance ($p < .05$) only tells you an effect is unlikely to be zero—**effect size** tells you whether it is practically meaningful. See [`guides/effect-sizes-and-power.md`](./guides/effect-sizes-and-power.md) for formulas.

| Measure | Used With | Small | Medium | Large | Calculator |
| --- | --- | --- | --- | --- | --- |
| **Cohen's *d*** | *t*-tests | `0.20` | `0.50` | `0.80` | [Effect Size](https://datatistics.app/calculators/effect-size) |
| **Eta-Squared ($\eta^2$)** | ANOVA | `0.01` | `0.06` | `0.14` | [One-Way ANOVA](https://datatistics.app/calculators/one-way-anova) |
| **Pearson's *r*** | Correlation | `0.10` | `0.30` | `0.50` | [Correlation](https://datatistics.app/calculators/correlation) |
| **$R^2$ (Variance Explained)** | Regression | `0.02` | `0.13` | `0.26` | [R-Squared](https://datatistics.app/calculators/r-squared) |
| **Cramér's *V* ($df^* = 1$)** | Chi-Square | `0.10` | `0.30` | `0.50` | [Chi-Square Independence](https://datatistics.app/calculators/chi-square-independence) |
| **Odds Ratio (OR)** | 2×2 / Logistic | `1.5` | `2.5` | `4.0+` | [Odds Ratio](https://datatistics.app/calculators/odds-ratio) |

Planning a study? Compute required sample size and statistical power ($1 - \beta \ge 0.80$) before collecting data:
- [Sample Size Calculator](https://datatistics.app/calculators/sample-size) · [Power Analysis Calculator](https://datatistics.app/calculators/power-analysis)

---

## 📊 4. Probability Distributions & Critical Value Tables

- **Normal & Continuous:** [Normal Distribution](https://datatistics.app/calculators/normal-distribution) · [t-Distribution](https://datatistics.app/calculators/t-distribution) · [Exponential Distribution](https://datatistics.app/calculators/exponential-distribution)
- **Discrete:** [Binomial Distribution](https://datatistics.app/calculators/binomial-distribution) · [Poisson Distribution](https://datatistics.app/calculators/poisson-distribution)
- **Lookup Tables:** [Z-Table](https://datatistics.app/learn/z-table) · [t-Table](https://datatistics.app/learn/t-table) · [Chi-Square Table](https://datatistics.app/learn/chi-square-table) · [F-Table](https://datatistics.app/learn/f-table)

---

## 🧹 5. Data Cleaning & Pre-Analysis Workflow

1. **Inspect schema & types:** Verify numeric columns aren't stored as strings and dates follow ISO-8601.
2. **Deduplicate & standardize:** Remove exact duplicate rows and trim/normalize categorical labels.
3. **Diagnose missingness:** Distinguish MCAR, MAR, and MNAR before imputing or dropping.
4. **Screen outliers:** Check $|z| > 3$ or $1.5 \times \text{IQR}$ without blindly deleting valid extreme observations.
5. **Run exploratory summaries & charts:** Inspect distributions and residuals before running inferential tests.

Useful browser tools (no upload to third-party servers required):
- [Online Data Cleaning Tool](https://datatistics.app/clean-data) · [Analyze CSV Online](https://datatistics.app/analyze-csv-online) · [Data Visualization Studio](https://datatistics.app/visualization)
- Full checklist: [`guides/data-cleaning-checklist.md`](./guides/data-cleaning-checklist.md)

---

## 💻 Code Cookbooks & Interactive CLI

- **Run the interactive CSV CLI on the included sample dataset:**
  ```bash
  pip install -r requirements.txt
  python code/stats_cli.py --csv data/sample_experiment.csv --describe post_score
  python code/stats_cli.py --csv data/sample_experiment.csv --ttest post_score --group group
  python code/stats_cli.py --csv data/sample_experiment.csv --corr study_hours post_score
  ```
- **Python (`scipy.stats` & `numpy`):** [`code/python_stats_cookbook.py`](./code/python_stats_cookbook.py)
- **R (base `stats`):** [`code/r_stats_cookbook.R`](./code/r_stats_cookbook.R)
- **Run tests:** `pytest -v`

---

## License

MIT © 2026 [DataTistics](https://datatistics.app/)
