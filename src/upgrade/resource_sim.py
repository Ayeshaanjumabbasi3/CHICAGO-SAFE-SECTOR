"""Independent fictional citywide CSP. No crime, geography or patrol inputs."""
from __future__ import annotations

import argparse
import json
import math
from numbers import Integral, Real
from time import perf_counter

CATEGORIES = ("Community outreach", "Emergency readiness", "Infrastructure support")
SERVICE_TYPES = ("Victim support teams", "Community outreach teams", "Emergency support teams")


def forecast_demand(forecast, proportions, capacity):
    """Convert a genuine citywide count forecast to declared conditional service demand."""
    point = float(forecast["estimate"])
    if not math.isfinite(point) or point < 0 or len(proportions) != 3 or len(capacity) != 3:
        raise ValueError("Forecast, demand proportions and service capacities must be finite and valid.")
    rows = []
    for name, share, weekly_capacity in zip(SERVICE_TYPES, proportions, capacity):
        if not math.isfinite(float(share)) or not 0 <= share <= 1 or int(weekly_capacity) < 1:
            raise ValueError("Demand shares must be between 0 and 1 and capacity must be positive.")
        demand = point * float(share)
        rows.append({"service": name, "demand": demand,
                     "required_units": math.ceil(demand / int(weekly_capacity)),
                     "capacity_per_unit": int(weekly_capacity)})
    return rows


def solve_service_demand(forecast, proportions, capacity, available, budget, unit_costs,
                         minimum=(0, 0, 0)):
    """Use the existing bounded CSP to maximize forecast-derived service coverage."""
    demand = forecast_demand(forecast, proportions, capacity)
    if len(available) != 3 or len(unit_costs) != 3 or len(minimum) != 3:
        raise ValueError("Exactly three resource categories are required.")
    if any(int(x) < 0 for x in (*available, *unit_costs, *minimum)) or any(int(x) < 1 for x in unit_costs):
        raise ValueError("Availability and minimums must be nonnegative and costs must be positive.")
    caps = tuple(min(int(a), item["required_units"]) for a, item in zip(available, demand))
    budget_units = min(200, sum(caps), budget // min(unit_costs))
    result = solve(budget_units, tuple(minimum), caps, caps,
                   tuple(max(item["demand"], 1.0) for item in demand), penalty=0.0)
    allocation = result.get("allocation") if result["feasible"] else None
    if allocation is not None:
        actual_cost = sum(x * c for x, c in zip(allocation, unit_costs))
        while actual_cost > budget:
            result = solve(max(0, budget_units - 1), tuple(minimum), caps, caps,
                           tuple(max(item["demand"], 1.0) for item in demand), penalty=0.0)
            budget_units -= 1
            allocation = result.get("allocation") if result["feasible"] else None
            if allocation is None:
                break
            actual_cost = sum(x * c for x, c in zip(allocation, unit_costs))
    rows = []
    for item, available_units, cost, allocated in zip(demand, available, unit_costs, allocation or (0, 0, 0)):
        service_capacity = allocated * item["capacity_per_unit"]
        covered = min(item["demand"], service_capacity)
        rows.append({**item, "available_units": int(available_units), "allocated_units": allocated,
                     "shortage_units": max(0, item["required_units"] - allocated),
                     "service_capacity": service_capacity, "covered_demand": covered,
                     "unmet_demand": max(0.0, item["demand"] - covered), "unit_cost": int(cost)})
    total_demand = sum(x["demand"] for x in rows)
    result.update(rows=rows, feasible=result["feasible"], total_cost=sum(x["allocated_units"]*x["unit_cost"] for x in rows),
                  remaining_budget=budget-sum(x["allocated_units"]*x["unit_cost"] for x in rows),
                  coverage=(sum(x["covered_demand"] for x in rows)/total_demand if total_demand else 1.0))
    return result


def objective(allocation, priorities, penalty=0.02):
    """Illustrative weighted log utility minus squared deviations from the mean."""
    mean = sum(allocation) / 3
    return sum(w * math.log1p(x) for w, x in zip(priorities, allocation)) - penalty * sum((x - mean) ** 2 for x in allocation)


def solve(budget, minimum=(0, 0, 0), maximum=(100, 100, 100), workload=(100, 100, 100),
          priorities=(1.0, 1.0, 1.0), penalty=0.02):
    started = perf_counter()
    if any(len(v) != 3 for v in (minimum, maximum, workload, priorities)):
        raise ValueError("Exactly three categories are required.")
    if any(isinstance(x, bool) or not isinstance(x, Integral) or x < 0 for x in (budget, *minimum, *maximum, *workload)):
        raise ValueError("Budget and bounds must be nonnegative integers.")
    if budget > 200:
        raise ValueError("This educational exhaustive solver supports budgets up to 200.")
    if any(isinstance(x, bool) or not isinstance(x, Real) or not math.isfinite(x) or x < 0 for x in (*priorities, penalty)):
        raise ValueError("Priorities and imbalance penalty must be finite and nonnegative.")
    caps = tuple(min(a, b) for a, b in zip(maximum, workload))
    violations = [f"{CATEGORIES[i]}: minimum {minimum[i]} exceeds maximum/workload cap {caps[i]}." for i in range(3) if minimum[i] > caps[i]]
    if sum(minimum) > budget:
        violations.append(f"Minimum allocations total {sum(minimum)}, exceeding budget {budget}.")

    def checks(values):
        return [{"Constraint": "Total allocation within budget", "Satisfied": sum(values) <= budget}] + [
            {"Constraint": f"{CATEGORIES[i]}: minimum / maximum / workload", "Satisfied": minimum[i] <= values[i] <= maximum[i] and values[i] <= workload[i]} for i in range(3)]

    # Equal allocation uses the whole budget, remainder assigned in category order.
    equal = tuple(budget // 3 + int(i < budget % 3) for i in range(3))
    equal_ok = all(row["Satisfied"] for row in checks(equal))
    baseline = {"allocation": equal, "feasible": equal_ok,
                "objective": objective(equal, priorities, penalty) if equal_ok else None,
                "violations": [row["Constraint"] for row in checks(equal) if not row["Satisfied"]]}
    result = {"feasible": False, "allocation": None, "total_allocated": None, "remaining": None,
              "objective": None, "equal_baseline": baseline, "constraints": [], "violations": violations,
              "explored_nodes": 0, "pruned_nodes": 0}
    if not violations:
        best, best_score = None, -math.inf

        def visit(prefix, remaining):
            nonlocal best, best_score
            result["explored_nodes"] += 1
            i = len(prefix)
            if i == 3:
                score = objective(prefix, priorities, penalty)
                if score > best_score + 1e-12 or (abs(score - best_score) <= 1e-12 and (best is None or prefix < best)):
                    best, best_score = prefix, score
                return
            # Exclude branches that leave insufficient budget for remaining minima.
            high = min(caps[i], remaining - sum(minimum[i+1:]))
            result["pruned_nodes"] += max(0, caps[i] - high)
            for value in range(minimum[i], high + 1):
                visit(prefix + (value,), remaining - value)

        visit((), budget)
        result.update(feasible=best is not None, allocation=best, objective=best_score,
                      total_allocated=sum(best), remaining=budget - sum(best), constraints=checks(best))
    result["runtime_seconds"] = perf_counter() - started
    return result


def render():
    import pandas as pd
    import streamlit as st
    from . import enabled
    if not enabled("resources"):
        return
    with st.expander("Forecast-Based Community Resource Planning"):
        forecast = st.session_state.get("upgrade_selected_forecast")
        try:
            from . import forecast as forecast_service
            from .data_sync import MANIFEST
            manifest = json.loads(MANIFEST.read_text())
            if not forecast or forecast.get("dataset_snapshot_id") != manifest.get("snapshot_id"):
                forecast = None
            else:
                selected_date = forecast.get("selected_date", forecast["target_week"])
                forecast = forecast_service.forecast_for_date(selected_date)
                forecast["dataset_snapshot_id"] = manifest.get("snapshot_id")
        except (OSError, ValueError, KeyError, TypeError):
            forecast = None
        if forecast is None or st.session_state.get("upgrade_forecast_mode") != "Future Forecasting":
            st.info("Choose Future Forecasting and a supported date in the sidebar to plan from its forecast.")
            return
        st.caption("Model forecast drives estimated community service demand. Service shares, capacities, availability and costs below are planning assumptions, not values learned from crime records.")
        observed_through = (pd.Timestamp(forecast["origin"]) + pd.Timedelta(days=6)).date()
        st.caption(f"Selected {forecast['selected_date']} · Target week {forecast['target_week']}–{forecast['target_end']} · Latest observed through {observed_through} · Model {forecast['model_version']} · Snapshot {forecast['dataset_snapshot_id']}")
        st.metric("Predicted incidents", f"{forecast['estimate']:,.0f}", f"Range {forecast['lower']:,.0f}–{forecast['upper']:,.0f}")
        budget = st.number_input("Available budget", 0, 100000, 1000, step=100, key="upgrade_csp_budget")
        proportions, capacities, available, costs, lows = [], [], [], [], []
        for i, col in enumerate(st.columns(3)):
            with col:
                st.write(f"**{SERVICE_TYPES[i]}**")
                proportions.append(st.number_input("Estimated share of incidents", 0.0, 1.0, (0.10, 0.08, 0.12)[i], step=0.01, key=f"upgrade_csp_share_{i}"))
                capacities.append(st.number_input("Cases per unit per week", 1, 1000, 20, key=f"upgrade_csp_capacity_{i}"))
                available.append(st.number_input("Available units", 0, 500, 10, key=f"upgrade_csp_available_{i}"))
                costs.append(st.number_input("Cost per unit", 1, 100000, 100, key=f"upgrade_csp_cost_{i}"))
                lows.append(st.number_input("Minimum units", 0, 500, 0, key=f"upgrade_csp_min_{i}"))
        signature = (forecast["target_week"], forecast["dataset_snapshot_id"], forecast["model_version"], budget, tuple(proportions), tuple(capacities), tuple(available), tuple(costs), tuple(lows))
        if st.button("Run Optimization", key="upgrade_csp_run"):
            scenarios = []
            for label, value in (("Lower", forecast["lower"]), ("Expected", forecast["estimate"]), ("Higher", forecast["upper"])):
                scenario = {**forecast, "estimate": value}
                scenarios.append((label, solve_service_demand(scenario, proportions, capacities, available, budget, costs, lows)))
            st.session_state["upgrade_csp_result"] = (signature, scenarios)
        saved = st.session_state.get("upgrade_csp_result")
        if not saved:
            return
        previous, scenarios = saved
        if previous != signature:
            st.info("Inputs changed. Click Run Optimization to calculate a new solution.")
            return
        for label, result in scenarios:
            st.subheader(f"{label} demand · {dict(Lower=forecast['lower'], Expected=forecast['estimate'], Higher=forecast['upper'])[label]:,.0f} incidents")
            table = pd.DataFrame(result["rows"])
            st.dataframe(table.rename(columns={"service":"Service", "required_units":"Required", "available_units":"Available", "allocated_units":"Allocated", "shortage_units":"Shortage", "service_capacity":"Capacity", "unmet_demand":"Unmet demand"})[["Service", "Required", "Available", "Allocated", "Shortage", "Capacity", "Unmet demand"]], hide_index=True)
            st.metric("Estimated service demand covered", f"{result['coverage']:.1%}", f"Budget used {result['total_cost']:,} · Remaining {result['remaining_budget']:,}")
            if not result["feasible"]:
                st.warning("Minimum resource requirements do not fit the available budget or resources.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--budget", type=int, default=60)
    parser.add_argument("--minimum", type=int, nargs=3, default=[10]*3)
    parser.add_argument("--maximum", type=int, nargs=3, default=[60]*3)
    parser.add_argument("--workload", type=int, nargs=3, default=[60]*3)
    parser.add_argument("--priorities", type=float, nargs=3, default=[1.0]*3)
    args = parser.parse_args()
    print(json.dumps(solve(args.budget, args.minimum, args.maximum, args.workload, args.priorities), indent=2))


if __name__ == "__main__":
    main()
