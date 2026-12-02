"""Interactive CLI for running statistical summaries and hypothesis tests on CSV files.

Usage:
    python code/stats_cli.py --csv data/sample_experiment.csv --describe post_score
    python code/stats_cli.py --csv data/sample_experiment.csv --ttest post_score --group group
    python code/stats_cli.py --csv data/sample_experiment.csv --corr study_hours post_score

Browser alternative (no Python setup): https://datatistics.app/analyze-csv-online
"""

import argparse
import csv
import math
from collections import defaultdict

import numpy as np
from scipy import stats


def load_csv(path):
    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def describe_column(rows, col):
    vals = np.array([float(r[col]) for r in rows if r.get(col, "") != ""], dtype=float)
    q1, med, q3 = np.percentile(vals, [25, 50, 75])
    iqr = q3 - q1
    sd = float(np.std(vals, ddof=1))
    mean = float(np.mean(vals))
    se = sd / math.sqrt(len(vals))
    ci_low, ci_high = stats.t.interval(0.95, df=len(vals) - 1, loc=mean, scale=se)
    return {
        "n": len(vals),
        "mean": mean,
        "sd": sd,
        "median": float(med),
        "iqr": float(iqr),
        "min": float(np.min(vals)),
        "max": float(np.max(vals)),
        "ci95": (float(ci_low), float(ci_high)),
    }


def run_two_group_ttest(rows, value_col, group_col):
    groups = defaultdict(list)
    for r in rows:
        if r.get(value_col, "") != "" and r.get(group_col, "") != "":
            groups[r[group_col]].append(float(r[value_col]))
    names = sorted(groups.keys())
    if len(names) != 2:
        raise ValueError(f"Expected exactly 2 groups in '{group_col}', found {names}")
    a = np.array(groups[names[0]], dtype=float)
    b = np.array(groups[names[1]], dtype=float)
    _, p_lev = stats.levene(a, b)
    t_welch, p_welch = stats.ttest_ind(a, b, equal_var=False)
    t_stud, p_stud = stats.ttest_ind(a, b, equal_var=True)
    u_stat, p_mwu = stats.mannwhitneyu(a, b, alternative="two-sided")
    s_pooled = math.sqrt(
        ((len(a) - 1) * np.var(a, ddof=1) + (len(b) - 1) * np.var(b, ddof=1))
        / (len(a) + len(b) - 2)
    )
    d = float((np.mean(a) - np.mean(b)) / s_pooled)
    return {
        "groups": names,
        "means": (float(np.mean(a)), float(np.mean(b))),
        "sds": (float(np.std(a, ddof=1)), float(np.std(b, ddof=1))),
        "levene_p": float(p_lev),
        "student_t": (float(t_stud), float(p_stud)),
        "welch_t": (float(t_welch), float(p_welch)),
        "mann_whitney_u": (float(u_stat), float(p_mwu)),
        "cohens_d": d,
    }


def run_correlation(rows, col_x, col_y):
    pairs = [
        (float(r[col_x]), float(r[col_y]))
        for r in rows
        if r.get(col_x, "") != "" and r.get(col_y, "") != ""
    ]
    x = np.array([p[0] for p in pairs], dtype=float)
    y = np.array([p[1] for p in pairs], dtype=float)
    r_p, p_p = stats.pearsonr(x, y)
    r_s, p_s = stats.spearmanr(x, y)
    return {
        "n": len(pairs),
        "pearson_r": float(r_p),
        "pearson_p": float(p_p),
        "r_squared": float(r_p ** 2),
        "spearman_rho": float(r_s),
        "spearman_p": float(p_s),
    }


def main():
    parser = argparse.ArgumentParser(description="Run quick statistics on a CSV file.")
    parser.add_argument("--csv", required=True, help="Path to CSV file")
    parser.add_argument("--describe", help="Numeric column to summarize")
    parser.add_argument("--ttest", help="Numeric outcome column for 2-group comparison")
    parser.add_argument("--group", help="Grouping column for --ttest")
    parser.add_argument("--corr", nargs=2, metavar=("X", "Y"), help="Two numeric columns to correlate")
    args = parser.parse_args()

    rows = load_csv(args.csv)
    if args.describe:
        res = describe_column(rows, args.describe)
        print(f"Summary for '{args.describe}' (n={res['n']}):")
        print(f"  Mean={res['mean']:.3f}, SD={res['sd']:.3f}, 95% CI=[{res['ci95'][0]:.3f}, {res['ci95'][1]:.3f}]")
        print(f"  Median={res['median']:.3f}, IQR={res['iqr']:.3f}, Range=[{res['min']:.3f}, {res['max']:.3f}]")
    if args.ttest:
        if not args.group:
            parser.error("--ttest requires --group")
        res = run_two_group_ttest(rows, args.ttest, args.group)
        g0, g1 = res["groups"]
        print(f"Two-Group Comparison on '{args.ttest}' ({g0} vs {g1}):")
        print(f"  {g0}: M={res['means'][0]:.3f}, SD={res['sds'][0]:.3f}")
        print(f"  {g1}: M={res['means'][1]:.3f}, SD={res['sds'][1]:.3f}")
        print(f"  Levene variance p={res['levene_p']:.4f}")
        print(f"  Student t={res['student_t'][0]:.3f} (p={res['student_t'][1]:.5f}), Cohen's d={res['cohens_d']:.3f}")
        print(f"  Welch   t={res['welch_t'][0]:.3f} (p={res['welch_t'][1]:.5f})")
        print(f"  Mann-Whitney U={res['mann_whitney_u'][0]:.1f} (p={res['mann_whitney_u'][1]:.5f})")
    if args.corr:
        res = run_correlation(rows, args.corr[0], args.corr[1])
        print(f"Correlation '{args.corr[0]}' vs '{args.corr[1]}' (n={res['n']}):")
        print(f"  Pearson  r={res['pearson_r']:.4f} (p={res['pearson_p']:.6f}), R^2={res['r_squared']:.4f}")
        print(f"  Spearman rho={res['spearman_rho']:.4f} (p={res['spearman_p']:.6f})")


if __name__ == "__main__":
    main()
