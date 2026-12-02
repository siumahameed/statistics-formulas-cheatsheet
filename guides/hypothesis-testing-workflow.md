# Hypothesis Testing & Assumption Diagnostics Workflow

Choosing the right statistical test requires checking **scale of measurement**, **sample pairing**, **normality**, and **variance homogeneity**.

```mermaid
flowchart TD
    A[Define Hypothesis] --> B{Outcome Type?}
    B -->|Continuous| C{How many groups?}
    B -->|Categorical| D{1 variable or 2+?}
    C -->|1 group vs benchmark| E[One-Sample t-Test / Wilcoxon]
    C -->|2 groups| F{Independent or Paired?}
    C -->|3+ groups| G{Independent or Repeated?}
    F -->|Independent| H{Normal + Equal Variance?}
    H -->|Yes| I[Independent t-Test]
    H -->|Normal, Unequal Var| J[Welch's t-Test]
    H -->|Non-normal| K[Mann-Whitney U]
    F -->|Paired| L{Differences Normal?}
    L -->|Yes| M[Paired t-Test]
    L -->|No| N[Wilcoxon Signed-Rank]
    G -->|Independent| O[One-Way ANOVA / Kruskal-Wallis]
    G -->|Repeated| P[Repeated-Measures ANOVA / Friedman]
    D -->|1 variable| Q[Chi-Square Goodness-of-Fit]
    D -->|2+ variables| R[Chi-Square Independence / Fisher's Exact]
```

---

## Step 1: Check Assumptions Before Running Parametric Tests

### 1. Normality
- **Visual checks:** Histogram, Q-Q plot, skewness ($|g_1| < 1$), excess kurtosis.
- **Formal test:** Shapiro-Wilk test ($p > .05$ suggests no strong departure from normality).
- **Note on large samples ($n \ge 30$ per group):** By the Central Limit Theorem, *t*-tests and ANOVA are robust to moderate skewness, though extreme outliers still distort means.

### 2. Homogeneity of Variance (Homoscedasticity)
- **Formal test:** Levene's test ($p > .05$ supports equal variances).
- **Best practice for 2 independent groups:** Use **Welch's *t*-test** by default—it performs nearly identically to Student's *t*-test when variances are equal and remains valid when they differ.
- Interactive tools: [Welch's t-Test Calculator](https://datatistics.app/calculators/welch-t-test) · [F-Test for Variances](https://datatistics.app/calculators/f-test)

### 3. Independence of Observations
- Each row must come from an independent subject/unit. If the same subjects are measured repeatedly, switch to [Paired t-Test](https://datatistics.app/calculators/paired-t-test) or [Repeated-Measures ANOVA](https://datatistics.app/calculators/repeated-measures-anova).

---

## Step 2: Parametric vs. Non-Parametric Quick Reference

| Parametric | Non-Parametric Equivalent | When to Switch |
| --- | --- | --- |
| [One-Sample t-Test](https://datatistics.app/calculators/one-sample-t-test) | Wilcoxon Signed-Rank | Strong skew or ordinal data with small $n$ |
| [Independent t-Test](https://datatistics.app/calculators/independent-t-test) | [Mann-Whitney U](https://datatistics.app/calculators/mann-whitney-u) | Heavy outliers, skewed distributions, or ordinal outcomes |
| [Paired t-Test](https://datatistics.app/calculators/paired-t-test) | [Wilcoxon Signed-Rank](https://datatistics.app/calculators/wilcoxon-signed-rank) | Non-normal difference scores ($d_i = x_{i,2} - x_{i,1}$) |
| [One-Way ANOVA](https://datatistics.app/calculators/one-way-anova) | [Kruskal-Wallis](https://datatistics.app/calculators/kruskal-wallis) | Non-normal residuals across 3+ groups |
| [Pearson Correlation](https://datatistics.app/calculators/correlation) | Spearman Rank Correlation | Monotonic but non-linear relationship or ordinal scales |

Still unsure? Try the interactive [Statistical Test Selector](https://datatistics.app/calculators/test-selector).
