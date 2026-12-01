"""Print synthetic comparator results used for the report."""
import json
from test_score import BASE, altered, Case, exact_comparator

suite={"base":BASE,"closure":altered(route=[0,4]),"inactive_zone":altered(need=[[0,1],[0,2]]),
       "no_stock":altered(stock=[0,0]),"arrival_zero":altered(arrival_bp=[[0,10000],[5000,2500]]),
       "changed_weights_and_capacity_costs":altered(cargo=[3,1],volume=[1,4],weight=[1,3])}
print(json.dumps({k:dict(case=c,result=exact_comparator(Case.from_dict(c))) for k,c in suite.items()},
                 sort_keys=True,indent=2))
