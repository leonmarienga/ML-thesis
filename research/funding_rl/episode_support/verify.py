"""Independent forward recurrence for miss tails; no historical inputs."""
from fractions import Fraction as F
import json
import sys
from pathlib import Path

def miss_mass(n,p):
    prob=[F(1)]
    for _ in range(n):
        new=[F(0)]*(len(prob)+1)
        for j,x in enumerate(prob):
            new[j]+=p*x
            new[j+1]+=(1-p)*x
        prob=new
    assert sum(prob)==1
    return prob

result=json.loads(Path(sys.argv[1]).read_text())
for label,record in result["levels"].items():
    target=F(label)
    n=record["finite_rank_episodes"]
    assert F(n,n+1)>=target>F(n-1,n)
    for misses,n in record["validation_episodes"].items():
        limit=int(misses)
        assert sum(miss_mass(n,target)[:limit+1])<=F(1,20)
        assert sum(miss_mass(n-1,target)[:limit+1])>F(1,20)
for label,control in result["duplicate_control"].items():
    assert control["covered_exchangeable_episode_ranks"]==5
    assert control["total_episode_ranks"]==6
    assert control["finite_valid_episode_rank"] is None
    assert 24<control["naive_rank"]<=30 and F(5,6)<F(label)
assert not result["shift_control"]["covered"]
print("Independent exact recurrence verified all 12 validation boundaries and rank controls")
