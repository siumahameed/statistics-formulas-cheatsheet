import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "code")))
import stats_cli  # noqa: E402

SAMPLE_CSV = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "data", "sample_experiment.csv")
)


def test_describe_column():
    rows = stats_cli.load_csv(SAMPLE_CSV)
    res = stats_cli.describe_column(rows, "post_score")
    assert res["n"] == 20
    assert 78.0 < res["mean"] < 80.0
    assert res["ci95"][0] < res["mean"] < res["ci95"][1]


def test_two_group_ttest():
    rows = stats_cli.load_csv(SAMPLE_CSV)
    res = stats_cli.run_two_group_ttest(rows, "post_score", "group")
    assert res["groups"] == ["control", "treatment"]
    assert res["means"][1] > res["means"][0]
    assert res["welch_t"][1] < 0.001
    assert abs(res["cohens_d"]) > 2.0


def test_correlation():
    rows = stats_cli.load_csv(SAMPLE_CSV)
    res = stats_cli.run_correlation(rows, "study_hours", "post_score")
    assert res["n"] == 20
    assert res["pearson_r"] > 0.90
    assert res["pearson_p"] < 1e-6
