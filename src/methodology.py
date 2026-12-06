"""How It Works page: a visual walk through every algorithm in Safe Sector (for users and the viva).

Every number shown here is read from files in models/ and reports/; nothing is hard-coded.
"""

import altair as alt
import pandas as pd
import streamlit as st

from src.config import MULTIPLIERS, REPORTS, RISK_WEIGHTS
from src.ui import FEATURE_LABELS, RISK_COLORS, callout, chip, esc, section, stat_tile, tiles


FEATURE_GROUPS = {
    "Own history": ["cnt_1w", "cnt_prev", "sum_4w", "sum_12w", "trend", "level_1w"],
    "Neighbors": ["nbr_cnt_1w", "nbr_sum_4w"],
    "City-wide": ["city_cnt_1w"],
    "Season": ["woy_sin", "woy_cos"],
    "Place (OSM + ACS)": ["pop_density", "n_school", "n_hospital", "n_bar", "n_industrial", "road_km",
                          "industrial_hops"],
    "Neighborhood type": [f"cl_{n}" for n in range(8)],
}

PSEUDOCODE = """greedy_allocate(graph, k, radius):
    chosen, covered = [], {}
    repeat k times:
        best = argmax over free cells c of  Σ risk_score(x) for x in cover(c) − covered
        chosen.append(best);  covered ∪= cover(best)
    return chosen

local_search(graph, chosen, radius, max_rounds=3):
    repeat up to max_rounds:
        for each unit u in chosen:
            try every free cell c:  gain = new covered risk − risk only u covered
            if best gain > 0: swap u → c          # keeps the number of units fixed
        stop early when no swap improves the plan"""


def pipeline_html(assets):
    meta = assets.metadata
    val = assets.validation
    steps = [
        ("cloud_download", "Data", f"{meta['raw_incidents']:,} Chicago incident records, 2018-2026", "fetch_data.py"),
        ("cleaning_services", "Cleaning", f"Violent types, valid coordinates → {meta['clean_incidents']:,} kept",
         "clean_data.py"),
        ("hexagon", "H3 grid", f"{meta['grid_cells']:,} cells at resolution 8 (≥5 past incidents)", "src/grid.py"),
        ("stacked_bar_chart", "Weekly labels", "Rank cells each week → Low / Medium / High", "src/grid.py"),
        ("location_city", "Static features", "OpenStreetMap places, roads, ACS population", "src/static.py"),
        ("bubble_chart", "K-Means", f"{len(assets.cluster_names)} neighborhood types from 7 static fields",
         "src/cluster.py"),
        ("table_chart", "Feature table", f"{len(assets.features)} inputs per cell-week", "src/features.py"),
        ("model_training", "LightGBM", f"{val['train_rows']:,} training rows, tuned on validation", "src/train.py"),
        ("hub", "Shared graph", "Risk becomes a travel-cost multiplier", "src/city_graph.py"),
        ("shield", "Patrol plan", "Greedy coverage + local search", "src/patrol.py"),
    ]
    cards = "".join(
        f'<div class="ss-flow__card"><div class="ss-flow__top"><span class="ss-step__num">{n:02d}</span>'
        f'<span class="ss-step__icon">{icon}</span></div><div class="ss-step__title">{esc(title)}</div>'
        f'<div class="ss-step__text">{esc(text)}</div><div class="ss-flow__file ss-mono">{esc(path)}</div></div>'
        for n, (icon, title, text, path) in enumerate(steps, start=1))
    return f'<div class="ss-flow">{cards}</div>'


def risk_band_html():
    names = ("Low", "Medium", "High")
    parts = "".join(f'<div style="--swatch:{color}"><b>{name}</b><span>{label}</span></div>'
                    for name, color, label in zip(names, RISK_COLORS, ("bottom third", "middle third", "top third")))
    return f'<div class="ss-band">{parts}</div>'


def toy_graph_html(mult):
    """A tiny path Patrol → Low → Medium → High showing the cost of entering each cell."""
    cells = ['<div class="ss-toy__cell ss-toy__cell--patrol"><b>Patrol</b><span>start</span></div>']
    cells += [f'<div class="ss-toy__cell" style="--fill:{fill}"><b>{name}</b><span>enter ×{mult[level]:.2f}</span></div>'
              for name, level, fill in (("Low", 0, "#51CA95"), ("Medium", 1, "#F0BA4C"), ("High", 2, "#EF7489"))]
    total = sum(mult.values())
    path = '<div class="ss-toy__arrow">→</div>'.join(cells)
    return (f'<div class="ss-toy">{path}</div>'
            f'<p class="ss-lead">Path cost = {mult[0]:.2f} + {mult[1]:.2f} + {mult[2]:.2f} = <b>{total:.2f}</b>, '
            f'versus {3 * mult[0]:.2f} through three Low cells.</p>')


def k_selection_chart():
    data = pd.read_csv(REPORTS / "k_selection.csv")
    base = alt.Chart(data).encode(x=alt.X("k:O", title="Number of clusters K", axis=alt.Axis(labelAngle=0)))
    inertia = base.mark_line(point=True, color="#F6C65B", strokeWidth=2.5).encode(
        y=alt.Y("inertia:Q", title="Inertia (lower = tighter)", axis=alt.Axis(titleColor="#A78BFA")),
        tooltip=["k:O", alt.Tooltip("inertia:Q", format=",.0f")])
    silhouette = base.mark_line(point=True, color="#6EE4E6", strokeWidth=2.5).encode(
        y=alt.Y("silhouette:Q", title="Silhouette (higher = better separated)", scale=alt.Scale(zero=False),
                axis=alt.Axis(titleColor="#6EE4E6")),
        tooltip=["k:O", alt.Tooltip("silhouette:Q", format=".4f")])
    best = data.loc[data["silhouette"].idxmax()]
    marker = alt.Chart(pd.DataFrame([best])).mark_rule(color="#F0BA4C", strokeDash=[5, 4]).encode(x="k:O")
    return alt.layer(inertia, silhouette, marker).resolve_scale(y="independent").properties(height=280), best


def feature_groups_html(features):
    groups = []
    for group, names in FEATURE_GROUPS.items():
        present = [name for name in names if name in features]
        if present:
            chips = "".join(chip(f"{FEATURE_LABELS.get(n, n)} · {n}") for n in present)
            groups.append(f'<div class="ss-fgroup"><div class="ss-fgroup__title">{esc(group)} '
                          f'<small>{len(present)}</small></div><div class="ss-chips">{chips}</div></div>')
    return "".join(groups)


def render(assets, header, split_timeline):
    meta = assets.metadata
    test, val = assets.test, assets.validation
    selected = val["selected_lightgbm"]
    header("How It Works")
    section("The pipeline", "Each stage feeds the next; the file that implements it is shown in each card",
            eyebrow="End to end")
    st.html(pipeline_html(assets))

    tabs = st.tabs(["Risk labels", "Time split", "Features", "K-Means", "LightGBM", "Shared graph",
                    "Patrol allocation", "Explainability", "Limitations & ethics"])
    with tabs[0]:
        st.markdown("Each week, every cell is ranked by its violent-incident count (ties share the average rank). "
                    "The rank is turned into a percentile and cut into thirds, so the three classes stay balanced "
                    "even when the city as a whole gets busier or quieter. The model predicts **next week's** level.")
        st.latex(r"\text{pct}_{c,w} = \frac{\operatorname{rank}(\text{count}_{c,w})}{N_\text{cells}}"
                 r"\qquad \text{level} = \begin{cases} \text{Low} & \text{pct} \le 1/3 \\ "
                 r"\text{Medium} & \text{pct} \le 2/3 \\ \text{High} & \text{otherwise} \end{cases}")
        st.html(risk_band_html())
    with tabs[1]:
        st.markdown("The split is by **time**, never random: the model always trains on the past and is scored on "
                    "the future. A random split would leak next week's information into training through the lag "
                    "features and inflate the score. One-week gaps stop labels from overlapping between periods.")
        st.altair_chart(split_timeline(meta), theme=None, alt="Training, validation and test periods")
    with tabs[2]:
        st.markdown(f"The model sees **{len(assets.features)} inputs** for each cell and origin week. Every value is "
                    "known at the origin week, so no future information is used.")
        st.html(feature_groups_html(assets.features))
    with tabs[3]:
        chart, best = k_selection_chart()
        st.markdown("K-Means groups cells into neighborhood types using only the **static** features "
                    "(population density, schools, hospitals, bars, industrial land, road length, hops to industry). "
                    "Inputs are log-transformed and standardized, then K is chosen by the highest silhouette score "
                    f"among candidates with at least five cells per cluster: **K = {int(best['k'])}** "
                    f"(silhouette {best['silhouette']:.3f}).")
        st.latex(r"\min_{\mu_1..\mu_K} \sum_{c} \lVert z_c - \mu_{k(c)} \rVert^2,\qquad "
                 r"z_c = \text{standardize}(\log(1 + x_c))")
        st.altair_chart(chart, theme=None, alt="Inertia and silhouette for each K")
        st.dataframe(pd.read_csv(REPORTS / "cluster_profiles.csv"), hide_index=True)
    with tabs[4]:
        st.markdown("LightGBM builds many small decision trees, each correcting the errors of the previous ones "
                    "(gradient boosting), with a softmax over the three classes. Training stops early when the "
                    "validation log loss stops improving; the settings with the best **validation macro-F1** are "
                    "kept, and the test year is scored **once** at the end.")
        st.latex(r"P(y = k \mid x) = \frac{e^{F_k(x)}}{\sum_j e^{F_j(x)}},\qquad F_k(x) = \sum_{t} f_{k,t}(x)")
        tiles([
            stat_tile("Selected leaves", selected["num_leaves"], "num_leaves", "violet", "account_tree"),
            stat_tile("Learning rate", selected["learning_rate"], "shrinkage", "cyan", "speed"),
            stat_tile("Trees used", selected["best_iteration"], "after early stopping", "low", "forest"),
            stat_tile("Test macro-F1", f"{test['lightgbm']['macro_f1']:.4f}",
                      f"baseline {test['baseline_last_week_level']['macro_f1']:.4f}", "med", "insights"),
        ])
        st.markdown("**Tuning log** (validation)")
        st.dataframe(pd.DataFrame(val["lightgbm_tuning_log"]), hide_index=True, column_config={
            "val_macro_f1": st.column_config.NumberColumn("Validation macro-F1", format="%.4f")})
    with tabs[5]:
        st.markdown("The city is **one directed graph** shared by every part of the app: nodes are H3 cells, edges "
                    "join neighboring hexagons. When the model writes new risk levels, edge costs, the patrol "
                    "allocator, the map and the event log all see the change immediately.")
        st.latex(r"\text{cost}(u \to v) = \text{base}(u, v) \times m_{\text{risk}(v)},\qquad "
                 rf"m = ({MULTIPLIERS[0]:.2f},\ {MULTIPLIERS[1]:.2f},\ {MULTIPLIERS[2]:.2f})")
        st.html(toy_graph_html(MULTIPLIERS))
        st.caption("Response cost = multi-source Dijkstra shortest path from the nearest patrol unit to each High cell.")
    with tabs[6]:
        st.markdown("Allocation is a **weighted maximum-coverage** problem. Each cell's risk score is the expected "
                    "level under the forecast; a unit covers every cell within the chosen number of hops.")
        weights = ", ".join(str(w) for w in RISK_WEIGHTS)
        st.latex(r"\text{risk\_score}(c) = " + r" + ".join(f"{w}\\,p_{{{name}}}" for w, name in
                                                         zip(RISK_WEIGHTS, ("low", "med", "high"))) +
                 r",\qquad \max_{|S| = k} \sum_{c \in \text{cover}(S, r)} \text{risk\_score}(c)")
        st.caption(f"Risk weights ({weights}) for Low, Medium, High.")
        st.code(PSEUDOCODE, language="text")
        replay = pd.read_csv(REPORTS / "test_year_coverage.csv")
        st.markdown(f"Over the **{len(replay)}-week test year**, model-based placement covered "
                    f"**{replay['coverage_model'].mean():.1%}** of real incidents versus "
                    f"**{replay['coverage_random'].mean():.1%}** for random placement.")
    with tabs[7]:
        st.markdown("For a chosen cell and class, LightGBM's exact **TreeSHAP** splits the class score into one "
                    "contribution per feature. The contributions plus the model bias add up exactly to the raw "
                    "score, so the explanation is faithful to the model, not an approximation.")
        st.latex(r"F_k(x) = \phi_0 + \sum_{i=1}^{M} \phi_i(x)")
    with tabs[8]:
        callout("<b>Reporting bias</b>: recorded incidents reflect reporting behavior and prior police activity, "
                "not all crime.<br><b>Feedback loops</b>: sending patrols to a cell can increase recorded incidents "
                "there, which can reinforce the next forecast.<br><b>Snapshots</b>: OpenStreetMap and ACS features "
                "are fixed snapshots applied to every historical week.<br><b>No demographics</b>: the model "
                "excludes demographic composition.<br><b>Decision support</b>: Safe Sector informs human planners; it "
                "does not replace their judgment.", tone="warning", title="Limitations and responsible use")
