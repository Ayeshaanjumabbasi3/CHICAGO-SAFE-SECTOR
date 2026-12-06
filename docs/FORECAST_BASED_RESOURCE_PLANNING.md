# Forecast-Based Community Resource Planning

The Simulation page retains the historical patrol replay at the top. The resource planning expander follows the replay results and is labelled separately.

## Forecast source

The planner reads the selected future date and prediction stored by the shared sidebar. It recomputes that week's prediction using the existing direct LightGBM model and current synchronized weekly history, then checks that the selected snapshot still matches the active manifest. The forecast's lower, central and upper incident counts feed three planning scenarios. Unsupported dates and historical replay mode do not produce a resource plan.

## Conditional planning assumptions

Crime records do not contain service use, staffing, cost or outcome labels. The planner therefore asks the user to set each service's estimated share of incidents, cases a unit can handle per week, available units, minimum units and unit cost. A service requirement is `ceiling(forecast incidents × assumed service share ÷ cases per unit per week)`. This is an illustrative capacity scenario and not a learned staffing recommendation.

The three scenarios use the existing bounded CSP to select allocations under service requirements, availability and budget. The page shows required, available, allocated and shortage units, estimated capacity, unmet demand, and demand coverage. Assumptions and model output are labelled separately.

## Limitations

The aggregate model forecasts citywide incident volume. It does not identify neighborhoods, infer police staffing, estimate real victim-service uptake or prove a service will prevent crime. No location-specific recommendation is made. The current CSP optimizes its existing weighted log utility over forecast-derived requirements, subject to unit availability, minimums and a budget expressed in cost units.

## Manual verification checklist

1. Open **Simulation** and confirm **Replay held-out weeks** appears before resource planning.
2. Set replay weeks to 1, patrol units to 10 and radius to 1. Run the historical simulation. Confirm its forecast, allocation, actual incident comparison, charts and event log still appear.
3. Scroll below the replay results and expand **Forecast-Based Community Resource Planning**.
4. In the sidebar, choose **Future Forecasting** and a supported future date. Confirm the planner shows the same selected date, target week, point forecast, interval, observed-through date, model version and snapshot as the shared forecast.
5. Set shares and weekly capacities to small values. Run optimization. Confirm lower, expected and higher scenarios show different forecast counts and recalculated required units.
6. Set available units to zero or set the budget to zero. Run again. Confirm allocated units are zero and shortages/unmet demand are visible.
7. Increase available units and budget. Run again. Confirm allocation and estimated service coverage update within the stated constraints.
8. Change the forecast date to another date in the same Monday–Sunday week. Confirm the forecast and planning demand stay the same. Change to another week and confirm the plan asks to be rerun with updated scenario values.
9. Switch to **Historical Replay** in the sidebar. Confirm planning shows the future-mode prompt and does not reuse a future plan as a historical result.
10. Refresh the dataset when the source is available. Confirm the displayed snapshot changes and the resource plan requires a new run.
