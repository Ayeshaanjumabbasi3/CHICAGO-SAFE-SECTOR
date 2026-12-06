import itertools
import math
import pytest
from src.upgrade.resource_sim import solve, objective


@pytest.mark.parametrize('budget', [0, 1, 5, 9])
@pytest.mark.parametrize('weights', [(1, 1, 1), (4, 1, 2), (0, 0, 0)])
def test_optimality_against_independent_bruteforce(budget, weights):
    result = solve(budget, (0, 0, 0), (5, 6, 4), (4, 6, 4), weights)
    feasible = [a for a in itertools.product(range(5), range(7), range(5)) if sum(a) <= budget]
    def score(a):
        return sum(w*math.log1p(x) for w,x in zip(weights,a)) - .02*sum((x-sum(a)/3)**2 for x in a)
    highest = max(map(score, feasible))
    expected = min(a for a in feasible if abs(score(a)-highest)<1e-12)
    assert result['allocation'] == expected
    assert result['objective'] == pytest.approx(highest)
    assert all(r['Satisfied'] for r in result['constraints'])
    assert result['runtime_seconds'] > 0
    assert result['explored_nodes'] >= len(feasible)


def test_infeasible_preflight_and_baseline():
    result = solve(50, (20, 20, 20))
    assert not result['feasible'] and result['explored_nodes'] == 0
    assert '60' in result['violations'][0]
    assert not solve(60, (20, 20, 20), (10, 50, 50))['feasible']
    assert not solve(60, (20, 20, 20), workload=(10, 50, 50))['feasible']
    result = solve(12, (5, 0, 0), (6, 6, 6))
    assert result['feasible'] and not result['equal_baseline']['feasible']


@pytest.mark.parametrize('kwargs', [{'budget': -1}, {'budget': 1.5}, {'budget': True}, {'budget': 201},
                                  {'budget': 5, 'priorities': (1, float('nan'), 1)},
                                  {'budget': 5, 'minimum': (0, -1, 0)}, {'budget': 5, 'maximum': (1, 2)}])
def test_invalid_inputs(kwargs):
    with pytest.raises(ValueError):
        solve(**kwargs)


def test_priorities_ties_pruning_and_independence():
    equal = solve(60, (10,)*3, (60,)*3)
    priority = solve(60, (10,)*3, (60,)*3, priorities=(4, 1, 1))
    assert priority['allocation'][0] > equal['allocation'][0]
    assert priority['objective'] >= priority['equal_baseline']['objective']
    assert priority['pruned_nodes'] > 0
    assert solve(9, priorities=(0,0,0), penalty=0)['allocation'] == (0,0,0)
    assert solve(60, (10,)*3, (60,)*3)['allocation'] == equal['allocation']
    # The pure solver's public signature has no data, graph or model argument.
    import inspect
    assert set(inspect.signature(solve).parameters) == {'budget','minimum','maximum','workload','priorities','penalty'}


def test_forecast_drives_service_requirements_and_shortages():
    from src.upgrade.resource_sim import forecast_demand, solve_service_demand

    forecast = {"estimate": 120.0, "lower": 80.0, "upper": 160.0}
    demand = forecast_demand(forecast, (0.1, 0.2, 0.05), (10, 20, 5))
    assert [item["required_units"] for item in demand] == [2, 2, 2]
    result = solve_service_demand(forecast, (0.1, 0.2, 0.05), (10, 20, 5),
                                  (1, 2, 1), 1000, (100, 100, 100))
    assert [item["allocated_units"] for item in result["rows"]] == [1, 2, 1]
    assert [item["shortage_units"] for item in result["rows"]] == [1, 0, 1]
    assert result["coverage"] == pytest.approx(39 / 42)


def test_forecast_uncertainty_changes_resource_need():
    from src.upgrade.resource_sim import forecast_demand

    low = forecast_demand({"estimate": 80}, (0.1, 0.1, 0.1), (10, 10, 10))
    high = forecast_demand({"estimate": 160}, (0.1, 0.1, 0.1), (10, 10, 10))
    assert [row["required_units"] for row in low] == [1, 1, 1]
    assert [row["required_units"] for row in high] == [2, 2, 2]
