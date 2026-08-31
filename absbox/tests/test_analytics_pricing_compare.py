import pandas as pd
import pytest

from absbox.exception import AbsboxError
from absbox.local.analytics import comparePricingByScenario


def _scenario_results():
    base_summary = pd.DataFrame(
        {"IRR": [0.07196, 0.264238], "WAL": [3.12, 2.45]},
        index=["A1", "B"],
    )
    stress_summary = pd.DataFrame(
        {"IRR": [0.139824, 0.200000], "WAL": [2.88, 2.10]},
        index=["A1", "B"],
    )
    return {
        "base_cpr": {"pricing": {"summary": base_summary}},
        "stress_cpr": {"pricing": {"summary": stress_summary}},
    }


@pytest.mark.analytics
def test_compare_pricing_by_scenario_metrics_as_rows():
    table = comparePricingByScenario(_scenario_results(), "A1", metrics=["IRR", "WAL"])

    assert list(table.columns) == ["base_cpr", "stress_cpr"]
    assert list(table.index) == ["IRR", "WAL"]
    assert table.loc["IRR", "base_cpr"] == pytest.approx(0.07196)
    assert table.loc["IRR", "stress_cpr"] == pytest.approx(0.139824)
    assert table.loc["WAL", "stress_cpr"] == pytest.approx(2.88)


@pytest.mark.analytics
def test_compare_pricing_by_scenario_all_metrics_when_unspecified():
    table = comparePricingByScenario(_scenario_results(), "B")

    assert set(table.index) == {"IRR", "WAL"}
    assert table.loc["IRR", "base_cpr"] == pytest.approx(0.264238)


@pytest.mark.analytics
def test_compare_pricing_by_scenario_missing_bond_raises():
    with pytest.raises(AbsboxError, match="Bond 'Z' not found"):
        comparePricingByScenario(_scenario_results(), "Z")


@pytest.mark.analytics
def test_compare_pricing_by_scenario_missing_pricing_raises():
    with pytest.raises(AbsboxError, match="no pricing summary"):
        comparePricingByScenario({"base_cpr": {"bonds": {}}}, "A1")


@pytest.mark.analytics
def test_compare_pricing_by_scenario_missing_metric_raises():
    with pytest.raises(AbsboxError, match="Metrics not found"):
        comparePricingByScenario(_scenario_results(), "A1", metrics=["IRR", "Z-spread"])
