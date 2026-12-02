"""Python Statistics Cookbook (scipy.stats + numpy).

Run: python code/python_stats_cookbook.py
Interactive equivalents: https://datatistics.app/calculators
"""

import numpy as np
from scipy import stats


def two_sample_tests():
    group_a = np.array([78, 82, 75, 88, 91, 79, 84, 77, 85, 80])
    group_b = np.array([71, 69, 74, 72, 68, 75, 70, 73, 67, 71])

    # 1. Assumption checks: Shapiro-Wilk normality & Levene variance equality
    _, p_norm_a = stats.shapiro(group_a)
    _, p_norm_b = stats.shapiro(group_b)
    _, p_levene = stats.levene(group_a, group_b)

    # 2. Student's t-test vs Welch's t-test vs Mann-Whitney U
    t_eq, p_eq = stats.ttest_ind(group_a, group_b, equal_var=True)
    t_welch, p_welch = stats.ttest_ind(group_a, group_b, equal_var=False)
    u_stat, p_mwu = stats.mannwhitneyu(group_a, group_b, alternative="two-sided")

    # 3. Cohen's d
    n1, n2 = len(group_a), len(group_b)
    s_pooled = np.sqrt(
        ((n1 - 1) * np.var(group_a, ddof=1) + (n2 - 1) * np.var(group_b, ddof=1))
        / (n1 + n2 - 2)
    )
    cohens_d = (np.mean(group_a) - np.mean(group_b)) / s_pooled

    print("=== Two-Sample Comparison ===")
    print(f"Shapiro-Wilk p: A={p_norm_a:.4f}, B={p_norm_b:.4f} | Levene p={p_levene:.4f}")
    print(f"Independent t-test: t={t_eq:.3f}, p={p_eq:.5f}, d={cohens_d:.3f}")
    print(f"Welch's t-test:     t={t_welch:.3f}, p={p_welch:.5f}")
    print(f"Mann-Whitney U:     U={u_stat:.1f}, p={p_mwu:.5f}\n")


def anova_and_kruskal():
    ctrl = [65, 68, 70, 63, 67]
    trt1 = [74, 78, 72, 76, 75]
    trt2 = [82, 85, 79, 88, 84]

    f_stat, p_anova = stats.f_oneway(ctrl, trt1, trt2)
    h_stat, p_kw = stats.kruskal(ctrl, trt1, trt2)
    print("=== 3-Group Comparison ===")
    print(f"One-Way ANOVA:  F={f_stat:.3f}, p={p_anova:.6f}")
    print(f"Kruskal-Wallis: H={h_stat:.3f}, p={p_kw:.6f}\n")


def chi_square_and_correlation():
    # 2x2 Contingency table
    table = np.array([[34, 16], [18, 32]])
    chi2, p_chi, dof, _ = stats.chi2_contingency(table, correction=False)
    n = table.sum()
    cramers_v = np.sqrt(chi2 / (n * (min(table.shape) - 1)))

    # Correlation & OLS
    x = np.array([2, 4, 6, 8, 10, 12])
    y = np.array([52, 60, 65, 74, 80, 88])
    r, p_r = stats.pearsonr(x, y)
    reg = stats.linregress(x, y)

    print("=== Categorical & Regression ===")
    print(f"Chi-Square: chi2({dof})={chi2:.3f}, p={p_chi:.4f}, Cramer's V={cramers_v:.3f}")
    print(f"Pearson r={r:.4f}, p={p_r:.5f}, R^2={reg.rvalue**2:.4f}, slope={reg.slope:.3f}")


if __name__ == "__main__":
    two_sample_tests()
    anova_and_kruskal()
    chi_square_and_correlation()
