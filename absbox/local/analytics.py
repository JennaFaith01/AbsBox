import pandas as pd 
from .base import china_bondflow_fields_s, english_bondflow_fields_s,english_bondflow_cash,china_bondflow_cash
from ..validation import vStr
from ..exception import AbsboxError
from toolz import get_in

def runYieldTable(api, d, bondName:str, p_assumps: dict, b_assumps: dict):
    """ a shortcut function to run a 'yield table' for a bond, with different pool assumptions

    :param api: the api object
    :type api: _type_
    :param d: the deal object
    :type d: _type_
    :param bondName: the bond name
    :type bondName: str
    :param p_assumps: a map of pool assumptions
    :type p_assumps: dict
    :param b_assumps: pricing assumption for bond
    :type b_assumps: tuple
    :return: _description_
    :rtype: _type_
    """
    assert isinstance(p_assumps, dict), f"pool assumption should be a map but got {type(p_assumps)}"
    
    rs = api.runByScenarios(d, poolAssump=p_assumps
                            , runAssump=[('pricing', b_assumps)]
                            , read=True)

    b_pricing = {k: v['pricing'].loc[ vStr(bondName)] for k, v in rs.items()}
    b_table = pd.concat(b_pricing.values(), axis=1)
    b_table.columns = list(b_pricing.keys())

    return b_table

run_yield_table = runYieldTable


def flow_by_scenario(rs, flowpath, node="col", rtn_df=True, ax=1, rnd=2):
    "pull flows from multiple scenario"
    r = None
    if node == "col":
        r = {k: get_in(flowpath[:-1], v)[flowpath[-1]] for k, v in rs.items()}    
    elif node == "idx":
        r = {k: get_in(flowpath[:-1], v).loc[flowpath[-1]] for k, v in rs.items()}    
    else:
        r = {k: get_in(flowpath, v) for k, v in rs.items()}
    if rtn_df:
        _vs = list(r.values())
        _ks = list(r.keys())
        r = pd.concat(_vs, keys=_ks, axis=ax)
    return r


def comparePricingByScenario(results: dict, bondName: str, metrics: list | None = None) -> pd.DataFrame:
    """Build a bond pricing metric table across scenarios from ``runByScenarios`` output.

    Use after ``API.runByScenarios(..., runAssump=[('pricing', ...)], read=True)``.
    Returns metrics as rows and scenario names as columns (same orientation as ``runYieldTable``).

    :param results: scenario name -> parsed run result with ``pricing.summary``
    :param bondName: bond name in the pricing summary index
    :param metrics: optional subset of summary columns (e.g. ``['IRR', 'WAL']``)
    """
    if not isinstance(results, dict) or not results:
        raise AbsboxError("❌ results must be a non-empty dict from runByScenarios(read=True)")

    bondName = vStr(bondName)
    by_scenario = {}

    for scen, resp in results.items():
        summary = get_in(["pricing", "summary"], resp)
        if summary is None:
            raise AbsboxError(
                f"❌ Scenario '{scen}' has no pricing summary — include runAssump=[('pricing', ...)]"
            )
        if bondName not in summary.index:
            raise AbsboxError(
                f"❌ Bond '{bondName}' not found in pricing summary for scenario '{scen}'"
            )
        by_scenario[scen] = summary.loc[bondName]

    table = pd.DataFrame(by_scenario)

    if metrics is not None:
        metrics = [vStr(m) for m in metrics]
        missing = [m for m in metrics if m not in table.index]
        if missing:
            raise AbsboxError(f"❌ Metrics not found in pricing summary: {missing}")
        table = table.loc[metrics]

    return table


compare_pricing_by_scenario = comparePricingByScenario