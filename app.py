"""Safe Sector Streamlit dashboard."""

import json
from dataclasses import dataclass
from datetime import date, datetime
from functools import lru_cache
from zoneinfo import ZoneInfo

import altair as alt
import joblib
import numpy as np
import pandas as pd
import streamlit as st
from shapely import orient_polygons
from shapely.geometry import mapping, shape

from src.city_graph import CityGraph
from src.config import LEVEL_NAMES, MODELS, MULTIPLIERS, PROC, REPORTS, ROOT
from src import methodology
from src.provenance import asset_revision
from src.explain import explain_row
from src.forecast import forecast_period, historical_series
from src.geo import cell_polygon
from src.patrol import (coverage_share, covered_cells, greedy_allocate, local_search, objective,
                        random_baseline, top_k_cells)
from src.simulate import COVERAGE_COLUMNS, STRATEGIES, WEEK, default_weeks, predict_week, run_simulation
from src.ui import (CLUSTER_COLORS, RISK_COLORS, RISK_FILLS, altair_theme, asset_uri, callout, chip, chips_html,
                    empty_state, esc, friendly, inject_css, page_header, risk_chip, section, stat_tile, tiles)
from src.validation import validate_cell, validate_radius, validate_steps, validate_units, validate_week


PAGES = ("Overview", "Risk Map", "Predict a Cell", "Patrol Allocation", "Simulation", "Model Evaluation",
         "How It Works")
NAV_ICONS = ("space_dashboard", "map", "my_location", "shield", "play_circle", "analytics", "schema")
NAV_LABELS = dict(zip(PAGES, NAV_ICONS))
SPLIT_NAMES = {"train": "Training", "val": "Validation", "test": "Test", "unlabeled": "Final forecast"}
MODEL_NAMES = {"baseline_last_week_level": "Last-week baseline", "logistic_regression": "Logistic regression",
               "lightgbm": "LightGBM"}


@dataclass(frozen=True)
class Assets:
    model: object
    features: list
    table: pd.DataFrame
    static: pd.DataFrame
    history: dict
    metadata: dict
    roads: list
    cluster_names: dict
    validation: dict
    test: dict


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


@st.cache_resource
def load_assets(revision):
    """Cache the current local data export and model revision."""
    model = joblib.load(MODELS / "lgbm.joblib")
    features = read_json(MODELS / "feature_list.json")
    table = pd.read_parquet(PROC / "app_table.parquet")
    static = pd.read_parquet(PROC / "cell_static.parquet").merge(
        pd.read_parquet(PROC / "clusters.parquet"), on="cell", validate="one_to_one")
    history = pd.read_csv(REPORTS / "hist_rank.csv").set_index("cell")["mean_count"].to_dict()
    metadata = read_json(PROC / "app_metadata.json")
    paths = pd.read_parquet(PROC / "app_roads.parquet")["path"]
    roads = [np.asarray(list(path), dtype=float).tolist() for path in paths]
    cluster_names = pd.read_csv(REPORTS / "cluster_profiles.csv").set_index("cluster")["name"].to_dict()
    if (features != list(model.feature_name_) or set(static["cell"]) != set(history) or
            set(static["cluster"]) != set(cluster_names)):
        raise ValueError("The deployment data and trained model use different inputs.")
    return Assets(model, features, table, static, history, metadata, roads, cluster_names,
                  read_json(REPORTS / "val_metrics.json"), read_json(REPORTS / "test_metrics.json"))


PAGE_INTRO = {
    "Overview": ("Command center", "Explore historical next-week cell classification and classroom allocation, alongside separate citywide count forecasts."),
    "Risk Map": ("City risk", "Historical classifier replay: each H3 cell shows risk for the displayed historical target week."),
    "Predict a Cell": ("Cell inspector", "Inspect one cell's forecast probabilities and the features that drove them."),
    "Patrol Allocation": ("Classroom allocation", "Historical graph simulation using greedy coverage and local search; not an operational deployment recommendation."),
    "Simulation": ("Weekly replay", "Replay held-out weeks: forecast, allocate, reveal real incidents, repeat."),
    "Model Evaluation": ("Model quality", "How the classifier performs on data it never saw during training."),
    "How It Works": ("Methodology", "From 2.16 million raw records to a weekly patrol plan: every algorithm, step by step."),
}


def week_chips(origin):
    return [chip(f"Origin {origin:%d %b %Y}"), chip(f"Target {origin + WEEK:%d %b %Y}", "cyan", dot=True)]


def header(page, title=None, origin=None, chips=None):
    """Page header: eyebrow, the page's st.title (tests read it), subtitle and week chips."""
    eyebrow, subtitle = PAGE_INTRO[page]
    page_header(eyebrow, title or page, subtitle,
                chips=(week_chips(origin) if origin is not None else []) + (chips or []),
                key=page.lower().replace(" ", "_"))


CHART_NOTES = {
    "Donut chart of forecast risk levels": "Cell counts show the forecast mix. Review High-risk share before planning patrols.",
    "Rows remaining after each cleaning step": "Each bar shows records retained after screening. Use this to judge the data behind the forecast.",
    "Timeline of the training, validation and test periods": "Periods run in time order. Test results show how the chosen model handled later weeks.",
    "Community areas with the most High-risk cells": "Longer bars mean more High-risk cells. Inspect these areas before placing patrols.",
    "Feature contributions to the selected class score": "Rightward bars raise this class score; leftward bars lower it. Review the strongest drivers before acting.",
    "Incidents 12, 4 and 1 weeks before the target week": "Recent counts show whether this cell's activity is rising or falling; compare them with the forecast.",
    "Observed coverage by placement strategy": "Higher coverage means more actual incidents fell within patrol reach. Compare the model plan with baselines.",
    "Weekly observed coverage by strategy": "Compare lines across weeks to see whether the model plan consistently covers more incidents.",
    "Units moved per replay week": "Peaks show weeks that required more redeployment. Use them to judge operational stability.",
    "Macro-F1 by model and split": "Higher macro-F1 means more balanced performance across risk levels. Compare test scores before trusting a model.",
    "Precision and recall by class": "Low recall means missed cells of that risk level. Check the weakest class before using forecasts.",
    "Confusion matrix heatmap for the test year": "The diagonal shows correct forecasts; off-diagonal cells show which risk levels get confused.",
    "Top features by split gain": "Longer bars mark features the model used more. Importance does not prove cause.",
    "Ordinal error by cluster": "Higher error identifies neighborhood types needing closer human review.",
    "Weekly coverage across the test year": "Compare weekly coverage with baselines to judge how reliably a patrol strategy performs.",
}


def explained_chart(chart, *, alt, **kwargs):
    st.altair_chart(chart, alt=alt, **kwargs)


def forecast(cg, assets, origin):
    rows = assets.table.loc[assets.table["week_start"].eq(origin)]
    if cg.G.graph.get("week_start") != origin:
        with st.spinner("Calculating this week's map forecast…", show_time=True):
            probabilities = predict_week(assets.model, assets.features, rows)
            cg.set_week(rows)
            cg.set_risk(probabilities)
            cg.set_patrols([])
            cg.log(0, f"Forecast updated for origin {origin.date()} and edge costs recomputed")
    return rows


def area_name(assets, area):
    return assets.metadata["areas"].get(str(int(area)), str(area))


def geo_feature(geometry, **properties):
    return {"type": "Feature", "geometry": geometry, "properties": properties}


@lru_cache(maxsize=2_000)
def hex_geometry(cell):
    return mapping(orient_polygons(cell_polygon(cell), exterior_cw=True))


MAP_SHAPE_STROKE = "#101624"
_MAP_STATIC = {}


def map_static(assets):
    """City outline and road GeoJSON never change: build them once per loaded data revision."""
    key = id(assets)
    if key not in _MAP_STATIC:
        outline = geo_feature(mapping(orient_polygons(shape(assets.metadata["city_geometry"]), exterior_cw=True)))
        routes = geo_feature({"type": "MultiLineString", "coordinates": assets.roads})
        _MAP_STATIC.clear()
        _MAP_STATIC[key] = (outline, routes)
    return _MAP_STATIC[key]


def cell_features(cg, assets, shading, risk_filter=None, forecast_volumes=None):
    features = {}
    forecast_volumes = forecast_volumes or {}
    forecast_values = np.asarray(list(forecast_volumes.values()), dtype="float64")
    forecast_cuts = np.quantile(forecast_values, [0.2, 0.4, 0.6, 0.8]) if len(forecast_values) else []
    forecast_palette = ["#152033", "#254569", "#4774A6", "#82A6DC", "#FFDB91"]
    for cell, node in cg.G.nodes(data=True):
        p_low, p_med, p_high = node["p"]
        expected = float(forecast_volumes.get(cell, 0.0))
        forecast_color = forecast_palette[int(np.searchsorted(forecast_cuts, expected, side="right"))] \
            if len(forecast_cuts) else forecast_palette[0]
        features[cell] = geo_feature(
            hex_geometry(cell), cell=cell, area=area_name(assets, node["community_area"]),
            risk=LEVEL_NAMES[node["risk_level"]], high_probability=p_high, medium_probability=p_med,
            low_probability=p_low, expected_incidents=expected, cluster=assets.cluster_names[node["cluster"]],
            fill=forecast_color if shading == "Forecast volume" else RISK_FILLS[node["risk_level"]] if shading == "Risk"
            else CLUSTER_COLORS[node["cluster"] % len(CLUSTER_COLORS)],
            opacity=0.14 if shading == "Risk" and risk_filter is not None
            and node["risk_level"] != risk_filter else (0.84 if shading == "Risk" else 0.72))
        features[cell]["id"] = cell
    return features


def map_spec(cg, assets, shading="Risk", roads=False, coverage=False, height=520,
             risk_filter=None, selectable=False, selected_id=None, forecast_volumes=None):
    """Vega-Lite spec for the layered city map.

    Altair builds the (small) chart structure against *named* data sources, and the GeoJSON is attached
    afterwards as plain lists. This avoids Altair deep-copying and validating ~1.6 million objects on
    every rerun (several seconds). Layer names are part of the test contract (learning/UI_CONTRACT.md).
    """
    outline, routes = map_static(assets)
    features = cell_features(cg, assets, shading, risk_filter, forecast_volumes)
    datasets = {"city": [outline]}
    layers = [
        alt.Chart(alt.Data(name="city"), name="city-glow").mark_geoshape(
            filled=False, stroke="#FFDB91", strokeWidth=7, strokeOpacity=0.16),
        alt.Chart(alt.Data(name="city"), name="city-outline").mark_geoshape(
            fill="#101624", fillOpacity=0.10, stroke="#41506A", strokeWidth=1.4),
    ]
    tooltip = [alt.Tooltip("properties.area:N", title="Community"), alt.Tooltip("properties.cell:N", title="Cell"),
               alt.Tooltip("properties.risk:N", title="Forecast"),
               alt.Tooltip("properties.high_probability:Q", title="High probability", format=".1%"),
               alt.Tooltip("properties.medium_probability:Q", title="Medium probability", format=".1%"),
               alt.Tooltip("properties.low_probability:Q", title="Low probability", format=".1%"),
               alt.Tooltip("properties.cluster:N", title="Cluster")]
    if forecast_volumes is not None:
        # Do not mix historical shares with a different week's classification probabilities.
        tooltip = tooltip[:2] + [alt.Tooltip("properties.expected_incidents:Q",
                                            title="Historical-share estimate", format=".1f")]
    if shading != "None":
        datasets["cells"] = list(features.values())
        hover = alt.selection_point(name="hover", fields=["id"], on="pointerover", clear="pointerout",
                                    empty=False)
        selected = alt.selection_point(name="selected_cell", fields=["id"], on="click",
                                       clear="dblclick", empty=False) if selectable else None
        cell_layer = (
            alt.Chart(alt.Data(name="cells"), name="cell-shading")
            .mark_geoshape(stroke=MAP_SHAPE_STROKE)
            .encode(color=alt.Color("properties.fill:N", scale=None, legend=None),
                    fillOpacity=alt.condition(hover, alt.value(1.0),
                                              alt.FillOpacity("properties.opacity:Q", scale=None)),
                    strokeWidth=alt.condition(selected, alt.value(2.4), alt.value(0.7))
                    if selected is not None else alt.condition(hover, alt.value(2.0), alt.value(0.7)),
                    stroke=alt.condition(selected, alt.value("#FFDB91"), alt.value(MAP_SHAPE_STROKE))
                    if selected is not None else alt.condition(hover, alt.value("#FFF5DD"), alt.value(MAP_SHAPE_STROKE)),
                    tooltip=tooltip)
            .add_params(hover))
        if selected is not None:
            cell_layer = cell_layer.add_params(selected)
        layers.append(cell_layer)
    if roads:
        datasets["roads"] = [routes]
        layers.append(alt.Chart(alt.Data(name="roads"), name="major-roads").mark_geoshape(
            filled=False, stroke="#B8C5D8", strokeOpacity=0.55, strokeWidth=0.7))
    patrols = cg.patrol_cells()
    if coverage and patrols:
        radius = cg.G.graph["patrol_radius"]
        datasets["covered"] = [features[cell] for cell in sorted(covered_cells(cg, patrols, radius))]
        layers.append(alt.Chart(alt.Data(name="covered"), name="patrol-covered")
                      .mark_geoshape(fill="#82A6DC", fillOpacity=0.18, stroke="#82A6DC", strokeWidth=1.5)
                      .encode(tooltip=tooltip))
        points = [{"lng": cg.G.nodes[cell]["lng"], "lat": cg.G.nodes[cell]["lat"], "unit": str(n),
                   "area": area_name(assets, cg.G.nodes[cell]["community_area"]), "cell": cell}
                  for n, cell in enumerate(patrols, start=1)]
        base = alt.Chart(alt.Data(values=points)).encode(
            longitude="lng:Q", latitude="lat:Q",
            tooltip=[alt.Tooltip("unit:N", title="Patrol unit"), alt.Tooltip("area:N", title="Community"),
                     alt.Tooltip("cell:N", title="Cell")])
        layers.append(base.mark_circle(size=620, color="#82A6DC", opacity=0.16).properties(name="patrol-halo"))
        layers.append(base.mark_circle(size=230, opacity=1, color="#152033", stroke="#82A6DC", strokeWidth=2)
                      .properties(name="patrol-points"))
        layers.append(base.mark_text(color="#FFFFFF", fontWeight="bold", fontSize=10.5, font="Inter")
                      .encode(text="unit:N").properties(name="patrol-markers"))
    if selectable and selected_id in features:
        datasets["selected"] = [features[selected_id]]
        layers.append(alt.Chart(alt.Data(name="selected"), name="selected-outline")
                      .mark_geoshape(filled=False, stroke="#FFDB91", strokeWidth=2.6))
    chart = (alt.layer(*layers).project(type="mercator", fit=outline).properties(height=height)
             .configure(background="transparent", view={"stroke": None}))
    spec = chart.to_dict(validate=False)
    # Paint the image inside Vega's canvas so it cannot be hidden by a chart wrapper.
    spec["layer"].insert(0, {
        "name": "gold-background",
        "data": {"values": [{"image": asset_uri("map_gold_background.png")}]},
        "mark": {"type": "image", "aspect": False, "align": "left", "baseline": "top",
                 "width": {"expr": "width"}, "height": {"expr": "height"}},
        "encoding": {"x": {"value": 0}, "y": {"value": 0},
                     "url": {"field": "image", "type": "nominal"}},
    })
    spec.setdefault("datasets", {}).update(datasets)
    return spec


def map_legend(cg, assets, shading):
    """Glass pill legend: risk levels with live counts, or cluster names with their colors."""
    if shading == "Risk":
        counts = np.bincount([node["risk_level"] for _, node in cg.G.nodes(data=True)], minlength=len(LEVEL_NAMES))
        items = "".join(f'<span><i style="--swatch:{color}"></i>{label} <b>{count}</b></span>'
                        for label, color, count in zip(LEVEL_NAMES, RISK_COLORS, counts))
    elif shading == "Neighborhood clusters":
        items = "".join(f'<span><i style="--swatch:{CLUSTER_COLORS[n % len(CLUSTER_COLORS)]}"></i>{esc(name)}</span>'
                        for n, name in sorted(assets.cluster_names.items()))
    else:
        return
    st.html(f'<div class="risk-legend" aria-label="Map legend">{items}</div>')


def selected_map_cell(selection):
    """Read either Vega-Lite point-selection shape without assuming a frontend version."""
    if isinstance(selection, list):
        return selected_map_cell(selection[0]) if selection else None
    if isinstance(selection, dict):
        value = selection.get("id", selection.get("properties.cell", selection.get("cell")))
        if value is not None:
            return selected_map_cell(value)
        properties = selection.get("properties")
        if properties is not None:
            return selected_map_cell(properties)
    return selection if isinstance(selection, str) else None


def reset_map(key):
    st.session_state[f"{key}_risk_filter"] = "All"
    st.session_state[f"{key}_selected_cell"] = None
    st.session_state[f"{key}_selection_epoch"] = st.session_state.get(f"{key}_selection_epoch", 0) + 1


def selected_cell_card(cg, assets, key):
    cell = st.session_state.get(f"{key}_selected_cell")
    if cell not in cg.G:
        st.html('<div class="ss-map-hint">Select a hexagon to see its forecast and community.</div>')
        return
    node = cg.G.nodes[cell]
    area = area_name(assets, node["community_area"])
    st.html(f'<div class="ss-map-selected"><div><span class="ss-eyebrow">Selected cell</span>'
            f'<strong>{esc(area)}</strong><small>H3 {esc(cell)}</small></div>'
            f'<div><b>{esc(LEVEL_NAMES[node["risk_level"]])} risk</b>'
            f'<span>High risk probability: {node["p"][2]:.1%}</span></div></div>')


def show_map(cg, assets, shading="Risk", roads=False, coverage=False, key="city-map", height=520,
             title=None, risk_filter=None, selectable=False, detail_beside=False):
    """Render the map inside a glass frame with a header strip and legend."""
    week = cg.G.graph.get("week_start")
    filter_key = f"{key}_risk_filter"
    if selectable and shading == "Risk":
        if filter_key not in st.session_state:
            st.session_state[filter_key] = "All"
        choice = st.session_state.get(filter_key, "All")
        risk_filter = LEVEL_NAMES.index(choice) if choice in LEVEL_NAMES else None
    with st.container(key=f"glass_map_{key.replace('-', '_')}"):
        right = [chip("H3 · resolution 8")]
        if week is not None:
            right.append(chip(f"Target {week + WEEK:%d %b %Y}", "cyan", dot=True))
        heading = f'<div class="ss-map-title">{esc(title)}</div>' if title else ""
        st.html(f'<div class="ss-map-head"><div>{heading}<div class="ss-eyebrow">Chicago · '
                f'{esc(shading if shading != "None" else "Outline")} view</div></div>{chips_html(right)}</div>')
        if selectable:
            st.button("Reset map", key=f"{key}_reset", icon=":material/restart_alt:",
                      on_click=reset_map, args=(key,))
        selected_id = st.session_state.get(f"{key}_selected_cell")
        cache_key = ("gold-canvas-v1", id(assets), week, shading, roads, coverage, height, risk_filter,
                     selectable, selected_id, tuple(cg.patrol_cells()))
        if st.session_state.get("map_spec_key") != cache_key:
            with st.spinner("Loading map layers…", show_time=True):
                st.session_state["map_spec_value"] = map_spec(
                    cg, assets, shading, roads, coverage, height, risk_filter, selectable, selected_id)
            st.session_state["map_spec_key"] = cache_key
        event = st.vega_lite_chart(
            spec=st.session_state["map_spec_value"],
            key=f"{key}-selection-{st.session_state.get(f'{key}_selection_epoch', 0)}",
            theme=None, on_select="rerun" if selectable and shading != "None" else "ignore",
            selection_mode="selected_cell" if selectable and shading != "None" else None,
            alt="Chicago H3 forecast map with selectable road, cluster and patrol layers")
        if selectable and shading == "Risk":
            counts = risk_counts(cg)
            st.segmented_control("Focus risk level", ["All", *LEVEL_NAMES],
                                 format_func=lambda value: f"{value} · " +
                                 (str(int(counts.sum())) if value == "All" else
                                  str(int(counts[LEVEL_NAMES.index(value)]))),
                                 key=filter_key, label_visibility="collapsed")
        else:
            map_legend(cg, assets, shading)
        if selectable and shading != "None":
            cell = selected_map_cell(event.selection.get("selected_cell", {}))
            if cell in cg.G:
                st.session_state[f"{key}_selected_cell"] = cell
            if not detail_beside:
                selected_cell_card(cg, assets, key)
    if shading == "Neighborhood clusters":
        st.caption(f"Colors show {len(assets.cluster_names)} neighborhood groups based on local features. They do not indicate risk levels.")
        with st.expander("Neighborhood group profiles"):
            st.dataframe(pd.DataFrame([{"Cluster": n, "Profile": name}
                                       for n, name in sorted(assets.cluster_names.items())]), hide_index=True)
    if roads:
        st.caption("Major driving roads © OpenStreetMap contributors")
    if coverage and cg.patrol_cells():
        st.caption(f"Cyan outline · {cg.G.graph['patrol_radius']}-hop coverage · numbered markers are patrol units")


@st.cache_data(show_spinner=False)
def test_year_replay():
    """52-week held-out replay saved by src/simulate.py (read-only)."""
    return pd.read_csv(REPORTS / "test_year_coverage.csv")


def risk_counts(cg):
    return np.bincount([node["risk_level"] for _, node in cg.G.nodes(data=True)], minlength=len(LEVEL_NAMES))


def risk_donut(counts):
    """Glass donut of predicted risk levels with the total in the middle."""
    data = pd.DataFrame({"level": LEVEL_NAMES, "cells": counts, "order": range(len(LEVEL_NAMES))})
    arc = alt.Chart(data).mark_arc(innerRadius=64, outerRadius=94, cornerRadius=5, padAngle=0.025).encode(
        theta=alt.Theta("cells:Q", stack=True),
        color=alt.Color("level:N", scale=alt.Scale(domain=LEVEL_NAMES, range=RISK_COLORS), legend=None),
        order=alt.Order("order:Q"),
        tooltip=[alt.Tooltip("level:N", title="Forecast"), alt.Tooltip("cells:Q", title="Cells")])
    total = pd.DataFrame({"text": [f"{int(counts.sum()):,}"], "sub": ["cells"]})
    number = alt.Chart(total).mark_text(font="Sora", fontSize=30, fontWeight=700, color="#FFF5DD", dy=-6).encode(
        text="text:N")
    label = alt.Chart(total).mark_text(fontSize=12, color="#B8C5D8", dy=18).encode(text="sub:N")
    return (arc + number + label).properties(height=215).configure_view(stroke=None)


def forecast_summary(cg, origin, final_origin):
    section("Risk breakdown", f"Forecast for the week of {origin + WEEK:%d %b %Y}")
    counts = risk_counts(cg)
    explained_chart(risk_donut(counts), theme=None, alt="Donut chart of forecast risk levels")
    for label, color, count in zip(LEVEL_NAMES, RISK_COLORS, counts):
        share = count / counts.sum()
        st.html(
            f'<div class="risk-row" style="--swatch:{color};--share:{share:.2%}">'
            f'<div class="risk-row-label"><span><i></i>{label}</span>'
            f'<span><strong>{count}</strong> <small>· {share:.1%}</small></span></div>'
            '<div class="risk-track" aria-hidden="true"><span></span></div></div>'
        )
    st.caption("Target observations unavailable in this snapshot." if final_origin
               else "Target observations available.")
    st.button("Explore risk map", icon=":material/arrow_outward:", width="stretch",
              on_click=open_risk_map)


def open_method():
    st.session_state["page"] = "How It Works"


def open_risk_map():
    st.session_state["page"] = "Risk Map"


def pipeline_strip(assets):
    """Six glass steps that summarize the method, with numbers read from the loaded assets."""
    f1 = assets.test["lightgbm"]["macro_f1"]
    steps = [
        ("database", "Clean data", f"{assets.metadata['clean_incidents']:,} violent incidents, 2018-2026"),
        ("hexagon", "H3 grid", f"{assets.metadata['grid_cells']:,} cells at resolution 8, weekly counts"),
        ("tune", "Features", f"{len(assets.features)} inputs: lags, neighbors, season, places"),
        ("bubble_chart", "K-Means", f"{len(assets.cluster_names)} neighborhood types from static features"),
        ("model_training", "LightGBM", f"Low / Medium / High next week · macro-F1 {f1:.3f}"),
        ("shield", "Patrol plan", "Greedy coverage + local search on the shared graph"),
    ]
    items = "".join(
        f'<div class="ss-step"><div class="ss-step__top"><span class="ss-step__num">{n:02d}</span>'
        f'<span class="ss-step__icon">{icon}</span></div><div class="ss-step__title">{esc(title)}</div>'
        f'<div class="ss-step__text">{esc(text)}</div></div>'
        for n, (icon, title, text) in enumerate(steps, start=1))
    st.html(f'<div class="ss-steps">{items}</div>')


def cleaning_funnel(metadata):
    """Rows remaining after each cleaning step that removed records (raw → final)."""
    remaining, rows = metadata["raw_incidents"], [("Raw records", metadata["raw_incidents"])]
    for step, removed in metadata["cleaning_steps"].items():
        if removed:
            remaining -= removed
            rows.append((f"− {step.lower()}", remaining))
    data = pd.DataFrame(rows, columns=["step", "rows"])
    data["label"] = data["rows"].map("{:,}".format)
    order = data["step"].tolist()
    bars = alt.Chart(data).mark_bar(cornerRadiusEnd=6, height=22).encode(
        x=alt.X("rows:Q", title=None, axis=alt.Axis(format="~s", tickCount=4)),
        y=alt.Y("step:N", sort=order, title=None, axis=alt.Axis(labelLimit=220)),
        color=alt.Color("step:N", sort=order, legend=None,
                        scale=alt.Scale(range=["#FFDB91", "#BA9057", "#82A6DC", "#82A6DC"])),
        tooltip=[alt.Tooltip("step:N", title="Step"), alt.Tooltip("rows:Q", title="Rows remaining", format=",")])
    text = bars.mark_text(align="left", dx=6, color="#FFF5DD", fontWeight=600).encode(text="label:N")
    return (bars + text).properties(height=40 * len(data) + 20)


def split_timeline(metadata):
    data = pd.DataFrame(metadata["splits"])
    data["Period"] = data["split"].map(SPLIT_NAMES)
    data["start"] = pd.to_datetime(data["first"])
    data["end"] = pd.to_datetime(data["last"]) + WEEK
    data["label"] = data["weeks"].map(lambda w: f"{w} wk")
    order = data["Period"].tolist()
    colors = ["#FFDB91", "#82A6DC", "#E9BA6A", "#EE7388"]
    bars = alt.Chart(data).mark_bar(cornerRadius=6, height=24).encode(
        x=alt.X("start:T", title=None, axis=alt.Axis(format="%Y", tickCount=8)),
        x2="end:T",
        y=alt.Y("Period:N", sort=order, title=None),
        color=alt.Color("Period:N", sort=order, scale=alt.Scale(range=colors), legend=None),
        tooltip=[alt.Tooltip("Period:N"), alt.Tooltip("first:N", title="First origin"),
                 alt.Tooltip("last:N", title="Last origin"), alt.Tooltip("weeks:Q", title="Weeks")])
    text = alt.Chart(data).mark_text(align="left", dx=8, color="#FFF5DD", fontWeight=600).encode(
        x="end:T", y=alt.Y("Period:N", sort=order), text="label:N")
    return (bars + text).properties(height=40 * len(data) + 20)


def overview(cg, assets, origin, final_origin):
    forecast(cg, assets, origin)
    counts = risk_counts(cg)
    with st.container(key="glass_hero"):
        text_col, art_col = st.columns([1.8, 1], vertical_alignment="center")
        with text_col:
            header("Overview", "Chicago weekly patrol planning", origin,
                   chips=[chip(f"{counts[2]:,} High-risk cells next week", "high", dot=True),
                          chip("Model: LightGBM", "violet")])
        art_col.html(f'<img class="ss-hero-art" src="{asset_uri("hero_glass.svg")}" alt="" aria-hidden="true">')

    model_f1 = assets.test["lightgbm"]["macro_f1"]
    baseline_f1 = assets.test["baseline_last_week_level"]["macro_f1"]
    replay = test_year_replay()
    uplift = replay["coverage_model"].mean() / replay["coverage_random"].mean()
    with st.container(key="kpis"):
        cards = st.columns(4)
        cards[0].metric("Cleaned incidents", f"{assets.metadata['clean_incidents']:,}",
                        f"from {assets.metadata['raw_incidents'] / 1e6:.2f}M raw records", delta_color="off",
                        delta_arrow="off", icon=":material/database:", height=178)
        cards[1].metric("Modeled H3 cells", f"{assets.metadata['grid_cells']:,}", "resolution 8 · ≈0.74 km² each",
                        delta_color="off", delta_arrow="off", icon=":material/hexagon:", height=178)
        cards[2].metric("Held-out macro-F1", f"{model_f1:.4f}", f"{(model_f1 - baseline_f1) * 100:+.2f} pts",
                        delta_description="vs. baseline", icon=":material/insights:", height=178)
        cards[3].metric("Coverage vs random", f"{uplift:.1f}×",
                        f"{replay['patrol_units'].iloc[0]} units · {replay['radius'].iloc[0]}-hop · {len(replay)} test weeks",
                        delta_arrow="off", icon=":material/shield:", height=178,
                        chart_data=(replay["coverage_model"] * 100).round(1).tolist(), chart_type="area")

    map_col, detail_col = st.columns([2.4, 1], gap="medium")
    with map_col:
        show_map(cg, assets, roads=True, key="overview-map", height=460,
                 title="Next-week risk map", selectable=True, detail_beside=True)
    with detail_col.container(key="glass_overview_cell"):
        selected_cell_card(cg, assets, "overview-map")
    with detail_col.container(key="glass_overview_risk"):
        forecast_summary(cg, origin, final_origin)

    section("How Safe Sector works", "From raw incident records to a weekly patrol plan", eyebrow="Pipeline")
    pipeline_strip(assets)
    st.button("See the full method", icon=":material/arrow_forward:", on_click=open_method)

    data_col, split_col = st.columns(2, gap="medium")
    with data_col.container(key="glass_data"):
        section("Data and cleaning", f"{assets.metadata['raw_incidents']:,} records screened → "
                                     f"{assets.metadata['clean_incidents']:,} violent incidents kept")
        explained_chart(cleaning_funnel(assets.metadata), theme=None, alt="Rows remaining after each cleaning step")
        st.html(chips_html([
            '<a class="ss-chip ss-chip--violet" href="https://data.cityofchicago.org/d/ijzp-q8t2" target="_blank">Chicago incident records ↗</a>',
            '<a class="ss-chip" href="https://data.cityofchicago.org/d/igwz-8jzy" target="_blank">Community areas ↗</a>',
            '<a class="ss-chip" href="https://data.cityofchicago.org/d/t68z-cikk" target="_blank">ACS population ↗</a>',
            '<a class="ss-chip" href="https://www.openstreetmap.org/copyright" target="_blank">OpenStreetMap ↗</a>',
        ]))
        with st.expander("Show cleaning table"):
            st.write("The pipeline screened Chicago incident records for date, coordinates, duplicate IDs and "
                     "violent-crime categories. It excludes the final two weeks from the cleaned observation window.")
            counts_table = pd.Series(assets.metadata["cleaning_steps"], name="Rows excluded")
            st.dataframe(counts_table, column_config={"_index": "Cleaning step"})
    with split_col.container(key="glass_split"):
        section("Chronological split", "Split by time, never at random, so the model is always scored on its future")
        explained_chart(split_timeline(assets.metadata), theme=None, alt="Timeline of the training, validation and test periods")
        with st.expander("Show split table"):
            split = pd.DataFrame(assets.metadata["splits"])
            split["split"] = split["split"].map(SPLIT_NAMES)
            st.dataframe(split.rename(columns={"split": "Period", "first": "First origin", "last": "Last origin",
                                               "weeks": "Weeks"}), hide_index=True)

    render_upgrade_freshness()
    with st.expander("Citywide incident-volume forecast · research estimate", expanded=True):
        render_upgrade_forecast(classification_origin=origin)

    from src.upgrade.context import render as render_context
    render_context()
    from src.upgrade.anomaly import render as render_anomalies
    render_anomalies()



@st.cache_resource
def _upgrade_forecast_bundle(revision):
    from src.upgrade.forecast import load_bundle
    return load_bundle()


def render_upgrade_freshness():
    """Render expandable data freshness details and the manual refresh control."""
    from src.upgrade import enabled
    if not enabled("freshness"):
        return
    from src.upgrade.data_sync import MANIFEST as SYNC_MANIFEST, STATUS as SYNC_STATUS, synchronize
    from src.upgrade.forecast import freshness_summary, weekly_series
    from src.forecast import historical_series

    try:
        manifest = json.loads(SYNC_MANIFEST.read_text(encoding="utf-8")) if SYNC_MANIFEST.exists() else {}
        attempt = json.loads(SYNC_STATUS.read_text(encoding="utf-8")) if SYNC_STATUS.exists() else {}
        series = weekly_series()
        freshness = freshness_summary(series, manifest, attempt)
        sync_at = freshness["last_successful_sync_utc"]
        sync_display = pd.Timestamp(sync_at).tz_convert("UTC").strftime("%d %b %Y · %I:%M %p UTC") if sync_at else "Not yet synchronized"
        latest_start = pd.Timestamp(freshness["latest_observed_week_start"])
        latest_end = pd.Timestamp(freshness["latest_observed_through"])
        eligible_start = pd.Timestamp(freshness["latest_eligible_week_start"])
        status = freshness["sync_status"]
        fetched = freshness["records_fetched"]

        # Refresh outcome messages survive the rerun after publishing the fresh manifest.
        outcome = st.session_state.pop("upgrade_sync_outcome", None)
        if outcome:
            if outcome["ok"]:
                stats = outcome["stats"]
                if stats.get("inserted_records", 0) == stats.get("updated_records", 0) == 0:
                    st.info(f"Dataset refresh succeeded; no new or revised eligible incidents were found. "
                            f"{stats.get('duplicate_records', 0):,} overlap records were unchanged.")
                else:
                    st.success(f"Dataset refreshed: {stats.get('inserted_records', 0):,} inserted, "
                               f"{stats.get('updated_records', 0):,} revised, "
                               f"{stats.get('duplicate_records', 0):,} unchanged overlap records.")
            else:
                st.error(f"Dataset refresh failed. The last valid snapshot remains active. {outcome['error']}")

        with st.expander("Data freshness", expanded=False):
            st.markdown("Source: [City of Chicago Data Portal](https://data.cityofchicago.org/resource/ijzp-q8t2.csv) · "
                        f"Dataset ID: **ijzp-q8t2** · Current Chicago date: **{freshness['current_chicago_date']}**")
            left, right = st.columns(2, gap="large")
            with left:
                st.markdown("**Latest complete observed week**  \n"
                            f"{latest_start:%d %B %Y} – {latest_end:%d %B %Y}")
                st.markdown(f"**Latest eligible complete week**  \n{eligible_start:%d %B %Y}")
                st.markdown(f"**Dataset age**  \n{freshness['dataset_age_days']} days")
                st.markdown(f"**Last successful synchronization**  \n{sync_display}")
            with right:
                st.markdown(f"**Last synchronization status**  \n{status}")
                st.markdown(f"**Reporting delay**  \n{freshness['reporting_delay_days']} days")
                st.markdown(f"**Source records fetched**  \n{f'{int(fetched):,}' if fetched is not None else 'Unavailable'}")
                stats_line = " · ".join(f"{label}: {f'{int(value):,}' if value is not None else 'Unavailable'}"
                                        for label, value in (("New", freshness["records_inserted"]),
                                                             ("Revised", freshness["records_updated"]),
                                                             ("Unchanged overlap", freshness["duplicate_records"])))
                st.markdown(f"**Incident record comparison**  \n{stats_line}")
            if freshness["stale"]:
                st.warning(f"Freshness warning: {freshness['warning']}")
            elif status == "Offline":
                st.info(f"Offline snapshot: {freshness['warning']}")
            elif status == "Failed":
                st.warning(f"Latest refresh failed: {freshness['warning']}")
            if st.button("Refresh Dataset", key="upgrade_refresh_dataset", icon=":material/sync:"):
                try:
                    from src.upgrade.sync_job import run as run_sync_job
                    with st.spinner("Fetching complete weeks, verifying outcomes and refreshing monitoring…"):
                        job = run_sync_job(reporting_delay_days=freshness["reporting_delay_days"])
                        result = job["sync"]
                    if job["status"] != "successful":
                        st.session_state["upgrade_sync_post_warning"] = str(job["steps"])
                    historical_series.cache_clear()
                    st.session_state["upgrade_sync_outcome"] = {"ok": True, "stats": result}
                    st.rerun()
                except Exception as exc:
                    st.session_state["upgrade_sync_outcome"] = {"ok": False, "error": str(exc)}
                    st.rerun()
            warning = st.session_state.pop("upgrade_sync_post_warning", None)
            if warning:
                st.warning(f"Dataset published, but some post-sync steps failed: {warning}")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        st.warning(f"Data freshness is unavailable: {exc}")


def _forecast_history_chart(series, bundle, horizon, selected_week=None, now=None):
    """Show observed counts and same-origin direct forecasts with intervals."""
    from src.upgrade.forecast import forecast_week

    from src.upgrade.forecast import _clock_values, week_start_for

    origin = pd.Timestamp(series.index.max())
    _, today = _clock_values(now)
    current_week = week_start_for(today)
    history = series.loc[:origin].tail(53).rename("count").rename_axis("week_start").reset_index()
    future_rows = []
    for step in range(1, horizon + 1):
        target = origin + pd.offsets.Week(step)
        if target <= current_week:
            continue
        forecast = forecast_week(target, series=series, bundle=bundle, now=now)
        future_rows.append({"week_start": target, "count": forecast["estimate"],
                            "lower": forecast["lower"], "upper": forecast["upper"],
                            "horizon": step, "kind": "Forecast", "selected": target == pd.Timestamp(selected_week) if selected_week else False})
    future = pd.DataFrame(future_rows)
    history["kind"] = "Observed"
    observed_line = alt.Chart(history).mark_line(point=True).encode(
        x=alt.X("week_start:T", title="Week starting Monday"),
        y=alt.Y("count:Q", title="Reported violent incidents"),
        color=alt.Color("kind:N", title="Series", scale=alt.Scale(domain=["Observed", "Forecast"], range=["#82A6DC", "#FFDB91"])),
        tooltip=[alt.Tooltip("week_start:T", title="Observed week"), alt.Tooltip("count:Q", title="Observed count", format=",.1f")])
    interval = alt.Chart(future).mark_area(color="#FFDB91", opacity=.24).encode(
        x=alt.X("week_start:T"), y=alt.Y("lower:Q", title="Reported violent incidents"), y2="upper:Q",
        tooltip=[alt.Tooltip("week_start:T", title="Forecast week"), alt.Tooltip("lower:Q", title="Lower bound", format=",.1f"),
                 alt.Tooltip("upper:Q", title="Upper bound", format=",.1f")])
    forecast_chart = alt.Chart(future).mark_line(point=True, strokeWidth=3).encode(
        x=alt.X("week_start:T"), y=alt.Y("count:Q"),
        color=alt.Color("kind:N", title="Series", scale=alt.Scale(domain=["Observed", "Forecast"], range=["#82A6DC", "#FFDB91"])),
        tooltip=[alt.Tooltip("week_start:T", title="Forecast week"), alt.Tooltip("horizon:Q", title="Horizon", format=".0f"),
                 alt.Tooltip("count:Q", title="Forecast count", format=",.1f")])
    origin_rule = alt.Chart(pd.DataFrame({"week_start": [origin]})).mark_rule(
        color="#FFF5DD", strokeDash=[5, 4], opacity=.7).encode(x="week_start:T")
    target_rule = alt.Chart(pd.DataFrame({"week_start": [pd.Timestamp(selected_week)]})).mark_rule(
        color="#E9BA6A", strokeDash=[2, 3], opacity=.9).encode(x="week_start:T") if selected_week else origin_rule
    return alt.layer(observed_line, interval, forecast_chart, origin_rule, target_rule).properties(height=275).interactive()


def _horizon_metrics_table(metrics):
    rows = []
    for key, values in sorted(metrics.items(), key=lambda item: int(item[0])):
        model_mae = float(values["mae"])
        last_mae = float(values["last_value_baseline"]["mae"])
        seasonal_mae = float(values["seasonal_naive_baseline"]["mae"])
        last = values["last_value_baseline"]
        seasonal = values["seasonal_naive_baseline"]
        rows.append({
            "Horizon (weeks)": int(key), "Test observations": int(values["n"]),
            "Test target range": f"{values['target_start']} – {values['target_end']}",
            "MAE": model_mae, "RMSE": float(values["rmse"]), "WAPE (%)": float(values["wape"]) * 100,
            "Interval coverage (%)": float(values["interval_coverage"]) * 100,
            "Mean interval width": float(values["mean_interval_width"]),
            "Last-value baseline MAE": last_mae, "Seasonal-naive baseline MAE": seasonal_mae,
            "Last-value skill (%)": (last_mae - model_mae) / last_mae * 100 if last_mae else None,
            "Seasonal-naive skill (%)": (seasonal_mae - model_mae) / seasonal_mae * 100 if seasonal_mae else None,
            "Model vs last-value": "Worse" if model_mae > last_mae else "Better or tied",
            "Model vs seasonal-naive": "Worse" if model_mae > seasonal_mae else "Better or tied",
        })
    return pd.DataFrame(rows)


def _horizon_mae_chart(metrics):
    rows = []
    for horizon, values in metrics.items():
        rows.extend([
            {"Horizon": int(horizon), "Method": "Trained model", "MAE": float(values["mae"])},
            {"Horizon": int(horizon), "Method": "Last-value baseline", "MAE": float(values["last_value_baseline"]["mae"])},
            {"Horizon": int(horizon), "Method": "Seasonal-naive baseline", "MAE": float(values["seasonal_naive_baseline"]["mae"])},
        ])
    frame = pd.DataFrame(rows)
    return alt.Chart(frame).mark_line(point=True).encode(
        x=alt.X("Horizon:Q", title="Forecast horizon (weeks)", axis=alt.Axis(tickMinStep=1)),
        y=alt.Y("MAE:Q", title="Mean absolute error (incidents)"),
        color=alt.Color("Method:N", title="Method", scale=alt.Scale(
            domain=["Trained model", "Last-value baseline", "Seasonal-naive baseline"],
            range=["#FFDB91", "#82A6DC", "#B49AE8"])),
        tooltip=[alt.Tooltip("Horizon:Q", format=".0f"), "Method:N", alt.Tooltip("MAE:Q", format=".2f")],
    ).properties(height=240).interactive()


def render_upgrade_forecast(classification_origin=None):
    """Render citywide forecasts and their evaluation results."""
    from src.upgrade import enabled
    if not enabled("forecast"):
        return
    from src.upgrade.forecast import (MODEL_MANIFEST_PATH, MODEL_PATH, METRICS_PATH, forecast_for_date,
                                     forecast_window, forecast_week, week_start_for, weekly_series)
    from src.upgrade.data_sync import MANIFEST as SYNC_MANIFEST

    metrics_path = METRICS_PATH
    if not metrics_path.exists():
        st.info("Aggregate forecast model is not trained yet. Run `python -m src.upgrade.forecast --train`.")
        return
    try:
        series = weekly_series()
        bundle = _upgrade_forecast_bundle((MODEL_MANIFEST_PATH.stat().st_mtime_ns, MODEL_PATH.stat().st_mtime_ns, MODEL_PATH.stat().st_size))
        metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
        origin = pd.Timestamp(series.index.max())
        selectable = forecast_window(origin)
        if not selectable["available"]:
            st.info(f"The latest data origin is {origin:%d %b %Y}; no future week remains inside the "
                    f"model's {bundle['max_horizon']}-week supported horizon (latest end date "
                    f"{selectable['latest_supported_date']}). Refresh eligible data when available.")
            return
        if st.session_state.get("upgrade_forecast_mode") == "Historical Replay":
            st.info("Historical Replay controls the original classifier. Switch the sidebar to Future Forecasting to change the aggregate target.")
        chosen = date.fromisoformat(st.session_state.get("upgrade_target_date", selectable["earliest_supported_date"]))
        target_week = week_start_for(chosen)
        selected = st.session_state.get("upgrade_selected_forecast")
        manifest = series.attrs.get("manifest", {})
        if selected and (selected.get("dataset_snapshot_id") != manifest.get("snapshot_id") or
                         selected.get("model_version") != bundle["model_version"]):
            st.info("Dataset/model changed while rendering. Refresh the page to use one consistent snapshot.")
            return
        result = selected or forecast_for_date(chosen, series=series, bundle=bundle)
        if st.button("Save forecast for later verification", key="save_weekly_forecast"):
            from src.upgrade.verification import save_forecast
            manifest = series.attrs.get("manifest") or json.loads(SYNC_MANIFEST.read_text(encoding="utf-8"))
            forecast_id = save_forecast(result, manifest)
            st.success(f"Forecast {forecast_id} saved. Its issued prediction will be retained for later verification.")
        st.caption(f"Selected date: {chosen:%d %B %Y} · Classification/sidebar origin: "
                   f"{pd.Timestamp(classification_origin).date() if classification_origin else 'unavailable'} · "
                   f"Citywide regression origin: {origin:%d %b %Y} · target week: {result['target_week']}–{result['target_end']} · "
                   f"horizon: {result['horizon']} week(s) · status: {result['forecast_status']} · model {result['model_version']}")
        snapshot_at = None
        snapshot_id = "unavailable"
        if SYNC_MANIFEST.exists():
            freshness = series.attrs.get("manifest") or json.loads(SYNC_MANIFEST.read_text(encoding="utf-8"))
            snapshot_at = freshness.get("fetched_at_utc")
            snapshot_id = freshness.get("snapshot_id", "unavailable")
        model_manifest = json.loads(MODEL_MANIFEST_PATH.read_text(encoding="utf-8")) if MODEL_MANIFEST_PATH.exists() else {}
        snapshot_label = pd.Timestamp(snapshot_at).tz_convert("UTC").strftime("%d %b %Y %H:%M:%S UTC") if snapshot_at else "unavailable"
        issue_label = pd.Timestamp(result["issued_at_utc"]).strftime("%d %b %Y %H:%M:%S UTC")
        st.caption(f"Forecast issued: {issue_label} · active dataset snapshot: {snapshot_id} (synced {snapshot_label}) · "
                   f"model training cutoff: {model_manifest.get('trained_through', 'unavailable')} · "
                   f"selected target period: {result['target_week']}–{result['target_end']}.")
        cols = st.columns(3)
        cols[0].metric("Estimated citywide incidents", f"{result['estimate']:,.0f}",
                       help="Direct LightGBM regression output for the selected weekly aggregate.")
        cols[1].metric("Lower empirical 90% bound", f"{result['lower']:,.0f}",
                       help="Horizon-specific validation residual interval, clamped at zero.")
        cols[2].metric("Upper empirical 90% bound", f"{result['upper']:,.0f}",
                       help="Horizon-specific validation residual interval; future coverage is not guaranteed.")
        baseline_cols = st.columns(2)
        baseline_cols[0].metric("Last-value baseline", f"{result['last_value_baseline']:,.0f}")
        baseline_cols[1].metric("Seasonal-naive baseline", f"{result['seasonal_naive']:,.0f}"
                                if result["seasonal_naive"] is not None else "Unavailable")
        metrics_match = metrics.get("model_version") == bundle.get("model_version")
        if metrics_match:
            horizon_metrics = metrics["metrics_by_horizon"].get(str(result["horizon"]), {})
            st.caption(f"Chronological test MAE {horizon_metrics.get('mae', float('nan')):,.1f} incidents; "
                       f"RMSE {horizon_metrics.get('rmse', float('nan')):,.1f}; "
                       f"held-out interval coverage {horizon_metrics.get('interval_coverage', float('nan')):.1%}. "
                       "Intervals describe historical residual variation and are not guaranteed coverage.")
        else:
            st.warning("Saved evaluation metrics belong to a different model version and are hidden. "
                       "Retrain/evaluate the aggregate model to refresh matching reports.")
        st.caption("Blue: observed · Gold: forecast · Shading: prediction interval")
        st.altair_chart(_forecast_history_chart(series, bundle, result["horizon"], target_week), width="stretch",
                        theme=None, key="upgrade_forecast_history_chart")
        if metrics_match:
            with st.expander("Historical test performance by horizon"):
                table = _horizon_metrics_table(metrics["metrics_by_horizon"])
                weak = table.loc[(table["Model vs last-value"] == "Worse") |
                                 (table["Model vs seasonal-naive"] == "Worse"), "Horizon (weeks)"].tolist()
                st.altair_chart(_horizon_mae_chart(metrics["metrics_by_horizon"]), width="stretch",
                                theme=None, key="upgrade_horizon_mae_chart")
                if weak:
                    st.warning("The trained model has higher MAE than at least one baseline at horizon(s): "
                               + ", ".join(map(str, weak)) + ". Review the table and comparison chart.")
                st.dataframe(table, width="stretch", hide_index=True,
                             column_config={
                                 "Test target range": st.column_config.TextColumn(help="First and last held-out target weeks."),
                                 "MAE": st.column_config.NumberColumn(format="%.2f", help="Mean absolute count error; lower is better."),
                                 "RMSE": st.column_config.NumberColumn(format="%.2f", help="Root mean squared count error; large misses weigh more."),
                                 "WAPE (%)": st.column_config.NumberColumn(format="%.2f%%", help="Total absolute error divided by total actual count."),
                                 "Interval coverage (%)": st.column_config.NumberColumn(format="%.2f%%", help="Share of held-out actuals inside the empirical interval."),
                                 "Mean interval width": st.column_config.NumberColumn(format="%.1f", help="Average upper minus lower bound in incident counts."),
                                 "Last-value baseline MAE": st.column_config.NumberColumn(format="%.2f", help="MAE using the last observed count as each prediction."),
                                 "Seasonal-naive baseline MAE": st.column_config.NumberColumn(format="%.2f", help="MAE using the observed count 52 weeks before target."),
                                 "Last-value skill (%)": st.column_config.NumberColumn(format="%.2f%%", help="Positive means lower MAE than the last-value baseline."),
                                 "Seasonal-naive skill (%)": st.column_config.NumberColumn(format="%.2f%%", help="Positive means lower MAE than the seasonal-naive baseline."),
                             })
        from src.upgrade.report_generator import render as render_reports
        render_reports(series, bundle, result)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        st.warning(f"Aggregate forecast is unavailable: {exc}")


def open_allocation():
    st.session_state["page"] = "Patrol Allocation"


def forecast_frame(cg, assets):
    """One row per cell with the current forecast (used for insights and the CSV download)."""
    rows = [{"cell": cell, "community_area": area_name(assets, node["community_area"]), "lat": node["lat"],
             "lng": node["lng"], "p_low": node["p"][0], "p_med": node["p"][1], "p_high": node["p"][2],
             "predicted_level": LEVEL_NAMES[node["risk_level"]]} for cell, node in cg.G.nodes(data=True)]
    return pd.DataFrame(rows).sort_values("p_high", ascending=False, kind="stable")


def top_cells_html(frame, n=8):
    items = "".join(
        f'<li><span class="ss-rank">{rank}</span><div class="ss-rank__body"><div class="ss-rank__name">'
        f'{esc(row.community_area)}</div><div class="ss-mono ss-rank__cell">{esc(row.cell)}</div>'
        f'<div class="ss-bar"><span style="width:{row.p_high:.1%}"></span></div></div>'
        f'<b class="ss-rank__value">{row.p_high:.1%}</b></li>'
        for rank, row in enumerate(frame.head(n).itertuples(), start=1))
    return f'<ol class="ss-rank-list">{items}</ol>'


def community_chart(frame, n=6):
    high = (frame.loc[frame["predicted_level"].eq("High")].groupby("community_area").size()
            .sort_values(ascending=False).head(n).rename("cells").reset_index())
    bars = alt.Chart(high).mark_bar(cornerRadiusEnd=5, height=16).encode(
        x=alt.X("cells:Q", title="High-risk cells", axis=alt.Axis(tickMinStep=1)),
        y=alt.Y("community_area:N", sort="-x", title=None, axis=alt.Axis(labelLimit=140)),
        color=alt.value("#EE7388"),
        tooltip=[alt.Tooltip("community_area:N", title="Community"), alt.Tooltip("cells:Q", title="High cells")])
    text = bars.mark_text(align="left", dx=5, color="#FFF5DD", fontWeight=600).encode(text="cells:Q")
    return (bars + text).properties(height=34 * len(high) + 30)


def risk_map(cg, assets, origin):
    header("Risk Map", origin=origin)
    forecast(cg, assets, origin)
    with st.container(key="glass_map_toolbar"):
        shade, roads, patrol = st.columns([2.2, 1, 1], vertical_alignment="center")
        shading = shade.radio("Cell shading", ["Risk", "Neighborhood clusters", "None"], horizontal=True)
        show_roads = roads.checkbox("Road network")
        show_coverage = patrol.checkbox("Patrol coverage")

    frame = forecast_frame(cg, assets)
    map_col, side_col = st.columns([3, 1.15], gap="medium")
    with map_col:
        show_map(cg, assets, shading, show_roads, show_coverage, height=640,
                 title="Forecast risk by cell", selectable=True, detail_beside=True)
        if show_coverage and not cg.patrol_cells():
            st.info("Run an allocation for this forecast week to show patrol coverage.")
            st.button("Go to Patrol Allocation", icon=":material/shield:", on_click=open_allocation)
    with side_col:
        with st.container(key="glass_map_cell_detail"):
            selected_cell_card(cg, assets, "city-map")
        with st.container(key="glass_top_cells"):
            section("Highest-risk cells", "Ranked by High-risk probability")
            st.html(top_cells_html(frame))
        with st.container(key="glass_top_areas"):
            section("Riskiest community areas", "Number of cells forecast High")
            explained_chart(community_chart(frame), theme=None, alt="Community areas with the most High-risk cells")
        with st.container(key="glass_risk_mix"):
            section("Risk mix")
            st.html(chips_html([chip(f"{label} · {count}", tone, dot=True) for label, tone, count
                                in zip(LEVEL_NAMES, ("low", "med", "high"), risk_counts(cg))]))
            st.download_button("Download forecast (CSV)", frame.to_csv(index=False).encode("utf-8"),
                               file_name=f"safe_sector_forecast_{origin + WEEK:%Y-%m-%d}.csv", mime="text/csv",
                               icon=":material/download:", width="stretch")
    mult = cg.mult
    callout(f"<b>Hexagon</b> = one H3 cell (≈0.74 km²). <b>Color</b> = the most likely risk level next week. "
            f"<b>Edge costs</b> rise ×{mult[1]:.2f} when entering a Medium cell and ×{mult[2]:.2f} when entering a "
            "High cell, so response routes avoid risky ground where they can.", tone="violet", title="How to read this map")


def locator_spec(cg, assets, cell, height=270):
    """Mini map: the whole grid faint, the cell's 1-hop neighbors outlined, the cell glowing."""
    outline, _ = map_static(assets)
    level = cg.G.nodes[cell]["risk_level"]
    neighbors = set(cg.G.successors(cell))
    others = [geo_feature(hex_geometry(c)) for c in cg.G if c != cell and c not in neighbors]
    chart = alt.layer(
        alt.Chart(alt.Data(name="loc_city"), name="locator-city").mark_geoshape(
            fill="rgba(246, 198, 91, 0.05)", stroke="#41506A", strokeWidth=1),
        alt.Chart(alt.Data(name="loc_grid"), name="locator-grid").mark_geoshape(
            fill="rgba(255, 255, 255, 0.06)", stroke="rgba(48, 36, 53, 0.9)", strokeWidth=0.4),
        alt.Chart(alt.Data(name="loc_nbrs"), name="locator-neighbors").mark_geoshape(
            fill="rgba(110, 228, 230, 0.18)", stroke="#82A6DC", strokeWidth=1),
        alt.Chart(alt.Data(name="loc_cell"), name="locator-cell").mark_geoshape(
            fill=RISK_FILLS[level], stroke="#FFFFFF", strokeWidth=2.2),
    ).project(type="mercator", fit=outline).properties(height=height).configure(
        background="transparent", view={"stroke": None})
    spec = chart.to_dict(validate=False)
    spec.setdefault("datasets", {}).update({
        "loc_city": [outline], "loc_grid": others,
        "loc_nbrs": [geo_feature(hex_geometry(c)) for c in neighbors],
        "loc_cell": [geo_feature(hex_geometry(cell))],
    })
    return spec


def probability_bar(p):
    segments = "".join(f'<span style="width:{value:.2%};--swatch:{color}" title="{label} {value:.1%}"></span>'
                       for label, color, value in zip(LEVEL_NAMES, RISK_COLORS, p))
    labels = "".join(f'<span><i style="--swatch:{color}"></i>{label} <b>{value:.1%}</b></span>'
                     for label, color, value in zip(LEVEL_NAMES, RISK_COLORS, p))
    return f'<div class="ss-prob"><div class="ss-prob__bar">{segments}</div><div class="ss-prob__labels">{labels}</div></div>'


def shap_chart(contributions, class_idx):
    data = contributions.rename_axis("feature").reset_index()
    data["label"] = data["feature"].map(friendly)
    data["text"] = data["contribution"].map("{:+.2f}".format)
    data["direction"] = np.where(data["contribution"] >= 0, "raises", "lowers")
    order = data["label"].tolist()
    color = alt.Color("direction:N", legend=None,
                      scale=alt.Scale(domain=["raises", "lowers"], range=["#E9BA6A", "#82A6DC"]))
    bars = alt.Chart(data).mark_bar(cornerRadius=4, height=18).encode(
        x=alt.X("contribution:Q", title=f"Contribution to the {LEVEL_NAMES[class_idx]} score (log-odds)"),
        y=alt.Y("label:N", sort=order, title=None, axis=alt.Axis(labelLimit=240)),
        color=color,
        tooltip=[alt.Tooltip("label:N", title="Feature"), alt.Tooltip("feature:N", title="Model input"),
                 alt.Tooltip("contribution:Q", title="Contribution", format="+.3f")])
    positive = bars.transform_filter(alt.datum.contribution >= 0).mark_text(
        align="left", dx=5, fontWeight=600, color="#FFF5DD").encode(text="text:N")
    negative = bars.transform_filter(alt.datum.contribution < 0).mark_text(
        align="right", dx=-5, fontWeight=600, color="#FFF5DD").encode(text="text:N")
    zero = alt.Chart(pd.DataFrame({"x": [0]})).mark_rule(color="rgba(255,255,255,0.35)", strokeWidth=1).encode(x="x:Q")
    return (bars + positive + negative + zero).properties(height=34 * len(data) + 40)


def lag_chart(node):
    data = pd.DataFrame({"when": ["12 weeks ago", "4 weeks ago", "1 week ago"],
                         "incidents": [node["lag_12w"], node["lag_4w"], node["lag_1w"]]})
    bars = alt.Chart(data).mark_bar(cornerRadiusEnd=5, width=46, color="#FFDB91").encode(
        x=alt.X("when:N", sort=None, title=None, axis=alt.Axis(labelAngle=0)),
        y=alt.Y("incidents:Q", title="Incidents in the week"),
        tooltip=["when:N", "incidents:Q"])
    mean = alt.Chart(pd.DataFrame({"y": [node["mean_4w"]], "label": [f"4-week average {node['mean_4w']:.2f}"]}))
    rule = mean.mark_rule(color="#82A6DC", strokeDash=[5, 4], strokeWidth=2).encode(y="y:Q")
    label = mean.mark_text(align="right", dy=-8, color="#82A6DC", fontWeight=600).encode(
        y="y:Q", text="label:N", x=alt.value(330))
    return (bars + rule + label).properties(height=200, width=340)


def fact_tiles(node, assets):
    facts = [
        ("groups", "Population density", f"{node['pop_density']:,.0f}", "people per km²"),
        ("school", "Schools", f"{node['n_school']:.0f}", "OpenStreetMap"),
        ("local_hospital", "Hospitals", f"{node['n_hospital']:.0f}", "OpenStreetMap"),
        ("local_bar", "Bars & nightlife", f"{node['n_bar']:.0f}", "OpenStreetMap"),
        ("route", "Road density", f"{node['road_km_per_km2']:.1f}", "km of road per km²"),
        ("factory", "Hops to industry", f"{node['industrial_hops']:.0f}", "graph steps"),
    ]
    tiles([stat_tile(label, value, sub, tone="violet", icon=icon) for icon, label, value, sub in facts], columns=6)


def _volume_forecast_bounds(latest_observation, today):
    """Calculate selectable future dates for the existing recursive volume model."""
    from src.forecast import MAX_DAILY_HORIZON, MAX_WEEKLY_HORIZON

    latest = pd.Timestamp(latest_observation).normalize()
    local_today = pd.Timestamp(today).normalize()
    daily_start = max(local_today + pd.offsets.Day(1), latest + pd.offsets.Day(1))
    daily_end = latest + pd.Timedelta(days=MAX_DAILY_HORIZON)
    latest_week_origin = latest - pd.offsets.Day(latest.dayofweek)
    next_full_week = max(latest_week_origin + pd.offsets.Week(1),
                         local_today - pd.offsets.Day(local_today.dayofweek) + pd.offsets.Week(1))
    weekly_end = latest_week_origin + pd.offsets.Week(MAX_WEEKLY_HORIZON) + pd.offsets.Day(6)
    next_month = local_today + pd.offsets.MonthBegin(1)
    last_full_month_end = daily_end if daily_end.is_month_end else daily_end - pd.offsets.MonthEnd(1)
    last_full_month_start = last_full_month_end.replace(day=1)
    return {"daily_start": daily_start, "daily_end": daily_end,
            "weekly_start": next_full_week, "weekly_end": weekly_end,
            "monthly_start": next_month, "monthly_end": last_full_month_start,
            "custom_start": daily_start, "custom_end": daily_end}


def cell_prediction(cg, assets, origin):
    header("Predict a Cell", origin=origin)
    rows = forecast(cg, assets, origin)
    try:
        render_volume_forecast(cg, assets)
    except (OSError, ValueError) as exc:
        st.session_state.pop("volume_forecast_result", None)
        st.warning(f"Citywide volume forecast unavailable: {exc}")
    render_cell_inspector(cg, assets, origin, rows)


def render_volume_forecast(cg, assets):
    """An expired citywide window must leave historical cell inspection available."""
    latest_observation = historical_series().index[-1]
    today = pd.Timestamp.now(tz="America/Chicago").date()
    bounds = _volume_forecast_bounds(latest_observation, today)
    with st.container(key="glass_future_forecast"):
        st.subheader("Crime volume forecast")
        cadence = st.radio("Forecast period", ["Daily", "Weekly", "Monthly", "Custom range"],
                           horizontal=True, key="volume_forecast_cadence")
        if cadence == "Custom range":
            if bounds["custom_start"] > bounds["custom_end"]:
                st.session_state.pop("volume_forecast_result", None)
                st.info("No future dates remain inside the daily model's supported horizon.")
                return
            d1, d2 = st.columns(2)
            start = pd.Timestamp(d1.date_input("Start date", value=bounds["custom_start"].date(),
                                               min_value=bounds["custom_start"].date(), max_value=bounds["custom_end"].date(),
                                               key="volume_forecast_start"))
            end = pd.Timestamp(d2.date_input("End date", value=bounds["custom_start"].date(),
                                             min_value=bounds["custom_start"].date(), max_value=bounds["custom_end"].date(),
                                             key="volume_forecast_end"))
            mode = "custom"
        elif cadence == "Weekly":
            if bounds["weekly_start"] > bounds["weekly_end"]:
                st.session_state.pop("volume_forecast_result", None)
                st.info("No complete future week remains inside the weekly model's supported horizon.")
                return
            start = pd.Timestamp(st.date_input("Week containing", value=bounds["weekly_start"].date(),
                                               min_value=bounds["weekly_start"].date(), max_value=bounds["weekly_end"].date(),
                                               key="volume_forecast_week"))
            start -= pd.Timedelta(days=start.dayofweek)
            end, mode = start + pd.Timedelta(days=6), "weekly"
        elif cadence == "Monthly":
            if bounds["monthly_start"] > bounds["monthly_end"]:
                st.session_state.pop("volume_forecast_result", None)
                st.info("No complete future month remains inside the daily model's supported horizon.")
                return
            selected = pd.Timestamp(st.date_input("Month", value=bounds["monthly_start"].date(),
                                                  min_value=bounds["monthly_start"].date(), max_value=bounds["monthly_end"].date(),
                                                  key="volume_forecast_month"))
            start = selected.replace(day=1)
            end, mode = start + pd.offsets.MonthEnd(0), "monthly"
        else:
            if bounds["daily_start"] > bounds["daily_end"]:
                st.session_state.pop("volume_forecast_result", None)
                st.info("No future dates remain inside the daily model's supported horizon.")
                return
            start = pd.Timestamp(st.date_input("Forecast date", value=bounds["daily_start"].date(),
                                               min_value=bounds["daily_start"].date(), max_value=bounds["daily_end"].date(),
                                               key="volume_forecast_day"))
            end, mode = start, "daily"
        selection = (latest_observation, mode, start, end)
        if st.session_state.get("volume_forecast_selection") != selection:
            st.session_state.pop("volume_forecast_result", None)
        st.session_state["volume_forecast_selection"] = selection
        if end < start:
            st.warning("Choose an end date on or after the start date.")
            return
        if st.button("Generate forecast", key="generate_volume_forecast", type="primary"):
            st.session_state.pop("volume_forecast_result", None)
            try:
                result = forecast_period(start, end, mode)
                result["issued_at_utc"] = pd.Timestamp.now(tz="UTC").isoformat()
                st.session_state["volume_forecast_result"] = result
            except ValueError as exc:
                st.error(str(exc))
        result = st.session_state.get("volume_forecast_result")
        if result:
            horizon_description = (f"{result['horizon']} days from daily origin (recursive daily model)"
                                   if result["cadence"] in {"monthly", "custom"}
                                   else f"{result['horizon']} {result['cadence']} steps from the latest observation")
            issued_at = result.get("issued_at_utc")
            issue_time = (pd.Timestamp(issued_at).tz_convert("UTC").strftime("%d %b %Y · %H:%M:%S UTC")
                          if issued_at else "Unavailable for this saved result")
            st.caption(f"Selected period: {result['target_start']:%d %b %Y} – "
                       f"{result['target_end']:%d %b %Y} · latest observation {latest_observation:%d %b %Y} · "
                       f"forecast origin {result['origin']:%d %b %Y} · issued {issue_time} · "
                       f"{horizon_description}")
            m1, m2, m3 = st.columns(3)
            m1.metric("Estimated incidents", f"{result['volume']:,.0f}")
            m2.metric("Historical error band · low", f"{result['lower']:,.0f}")
            m3.metric("Historical error band · high", f"{result['upper']:,.0f}")
            backtest = read_json(REPORTS / "upgrade/recursive_backtest_v2.json")
            st.caption("Recursive LightGBM volume forecast. The error band comes from a chronological "
                       f"calibration period; final holdout coverage was "
                       f"{backtest['daily']['calibrated_error_band_coverage']:.0%} daily and "
                       f"{backtest['weekly']['calibrated_error_band_coverage']:.0%} weekly, so it is "
                       "not a guaranteed interval. This is a citywide total.")
            with st.expander("Chronological backtest", expanded=False):
                evaluation = backtest
                rows_eval = []
                for name in ("daily", "weekly"):
                    scores = evaluation[name]
                    rows_eval.append({"Cadence": name.title(), "Model MAE": round(scores["model_mae"], 1),
                                      "Seasonal baseline MAE": round(scores["seasonal_baseline_mae"], 1),
                                      "Model RMSE": round(scores["model_rmse"], 1),
                                      "Seasonal baseline RMSE": round(scores["seasonal_baseline_rmse"], 1),
                                      "Error-band coverage": f"{scores['calibrated_error_band_coverage']:.1%}"})
                st.dataframe(pd.DataFrame(rows_eval), hide_index=True, width="stretch")
                st.caption(f"Final recursive holdout contains {evaluation['daily']['holdout_periods']} days and "
                           f"{evaluation['weekly']['holdout_periods']} weeks. Lower errors are better; the "
                           "model and baseline are compared over identical fixed-origin recursive paths. "
                           "Long-horizon and aggregate intervals remain heuristic.")
                aggregate_path = REPORTS / "upgrade/recursive_aggregate_metrics.json"
                if aggregate_path.exists():
                    aggregate = read_json(aggregate_path)
                    table = pd.DataFrame(aggregate["results"]).rename(columns={
                        "mode": "Period", "n": "Test periods", "mae": "MAE", "rmse": "RMSE",
                        "wape": "WAPE (%)", "coverage": "Coverage (%)",
                        "baseline_mae": "Seasonal baseline MAE", "mean_interval_width": "Mean band width"})
                    table[["WAPE (%)", "Coverage (%)"]] *= 100
                    st.dataframe(table.round(2), hide_index=True, width="stretch")
                    st.caption(aggregate["limitation"])
                    st.warning("Monthly/custom aggregate bands have poor historical coverage. "
                               "Treat these as exploratory estimates; the seasonal baseline also "
                               "outperformed the aggregate model in this backtest.")
            demand = historical_series()
            prior_start, prior_end = result["target_start"]-pd.DateOffset(years=1), result["target_end"]-pd.DateOffset(years=1)
            prior = demand.loc[prior_start:prior_end]
            if not prior.empty:
                st.caption(f"Historical demand in the comparable prior-year dates: {prior.sum():,.0f} incidents")
            cell_demand = pd.Series(assets.history, dtype="float64").clip(lower=0)
            if cell_demand.sum() > 0:
                forecast_cells = (cell_demand / cell_demand.sum() * result["volume"]).to_dict()
                st.caption("Historical-share illustration · Not a cell risk forecast")
                st.vega_lite_chart(spec=map_spec(cg, assets, shading="Forecast volume", height=360,
                                                 forecast_volumes=forecast_cells), theme=None,
                                   key="future-volume-map", alt="Historical-share allocation of future incident volume")
                projected = pd.Series(forecast_cells).nlargest(10)
                st.caption("Historical concentrations · Volumes distributed by historical share")
                st.dataframe(pd.DataFrame({"H3 cell": projected.index,
                                           "Historical mean / week": cell_demand.reindex(projected.index).values,
                                           "Estimated incidents in selected period": projected.values}),
                             hide_index=True, width="stretch")


def render_cell_inspector(cg, assets, origin, rows):
    areas = sorted({node["community_area"] for _, node in cg.G.nodes(data=True)}, key=lambda n: area_name(assets, n))
    with st.container(key="glass_cell_select"):
        area_col, cell_col, info_col = st.columns([1, 1, 1.1], vertical_alignment="bottom")
        area = area_col.selectbox("Community area", [0, *areas],
                                  format_func=lambda n: "All community areas" if n == 0 else area_name(assets, n))
        cells = sorted(cell for cell, node in cg.G.nodes(data=True) if area == 0 or node["community_area"] == area)
        cell = validate_cell(cell_col.selectbox("Cell", cells, key=f"predict_cell_{area}"), cells)
        node = cg.G.nodes[cell]
        info_col.html(chips_html([chip(assets.cluster_names[node["cluster"]], "violet"),
                                  chip(f"{node['lat']:.4f}, {node['lng']:.4f}")]))
    predicted = node["risk_level"]
    community = area_name(assets, node["community_area"])

    profile_col, locator_col = st.columns([1.35, 1], gap="medium")
    with profile_col.container(key="glass_cell_profile"):
        st.html(f'<div class="ss-risk-badge ss-risk-badge--{("low", "med", "high")[predicted]}">'
                f'<i></i>{LEVEL_NAMES[predicted]} risk forecast</div>')
        st.subheader(f"{LEVEL_NAMES[predicted]} risk · {community}")
        cards = st.columns(3)
        for card, label, probability in zip(cards, LEVEL_NAMES, node["p"]):
            card.metric(f"{label} probability", f"{probability:.1%}")
        st.html(probability_bar(node["p"]))
        st.html(f'<p class="ss-lead">The model is <b>{node["p"][predicted]:.1%}</b> confident this cell will be '
                f'<b>{LEVEL_NAMES[predicted]}</b> risk in the week of <b>{origin + WEEK:%d %b %Y}</b>.</p>')
    with locator_col.container(key="glass_cell_locator"):
        section("Where it is", f"{community} · highlighted cell and its {cg.G.out_degree(cell)} neighbors")
        st.vega_lite_chart(spec=locator_spec(cg, assets, cell), theme=None, key="cell-locator",
                           alt="Locator map of the selected cell")

    section("Neighborhood facts", "Static features of this cell from OpenStreetMap and the ACS")
    fact_tiles(node, assets)

    with st.container(key="glass_cell_explain"):
        class_idx = st.selectbox("Explain class", list(range(len(LEVEL_NAMES))), index=predicted,
                                 format_func=LEVEL_NAMES.__getitem__)
        row = rows.loc[rows["cell"].eq(cell)]
        contributions, bias = explain_row(assets.model, row, assets.features, class_idx=class_idx)
        st.subheader("What influenced this prediction")
        st.caption(f"TreeSHAP contributions to the {LEVEL_NAMES[class_idx]} score before softmax. "
                   f"Model bias {bias:+.3f}.")
        explained_chart(shap_chart(contributions, class_idx), theme=None,
                        alt="Feature contributions to the selected class score")
        top = contributions.index[0]
        verb = "pushed the" if contributions.iloc[0] >= 0 else "pulled the"
        direction = "up" if contributions.iloc[0] >= 0 else "down"
        st.html(f'<p class="ss-lead"><b>{esc(friendly(top))}</b> {verb} {LEVEL_NAMES[class_idx]} score '
                f'{direction} the most (<b>{contributions.iloc[0]:+.2f}</b>). Bars to the right raise the score, '
                'bars to the left lower it.</p>')
        with st.expander("Feature values and contributions"):
            detail = contributions.rename_axis("Feature").reset_index()
            detail["Meaning"] = detail["Feature"].map(friendly)
            detail["Observed value"] = row[detail["Feature"].to_list()].iloc[0].to_numpy()
            st.dataframe(detail, hide_index=True)
    with st.expander("Observed incident history"):
        explained_chart(lag_chart(node), theme=None, alt="Incidents 12, 4 and 1 weeks before the target week")
        observed = pd.DataFrame({
            "Measure": ["1 week before target", "4 weeks before target", "12 weeks before target",
                        "Average weekly count over the last 4 weeks", "Road length per square kilometer"],
            "Value": [node["lag_1w"], node["lag_4w"], node["lag_12w"], node["mean_4w"],
                      node["road_km_per_km2"]],
        })
        st.dataframe(observed, hide_index=True)


def response_metrics(cg, expected=None):
    """Response-cost tiles (labels are test contracts). Optional 4th tile: expected risk covered."""
    costs = cg.response_costs()
    high = {cell for cell, node in cg.G.nodes(data=True) if node["risk_level"] == 2}
    reachable = high & costs.keys()
    maximum = max((costs[cell] for cell in reachable), default=None)
    unreachable = len(high) - len(reachable)
    with st.container(key=f"kpis_response_{'alloc' if expected is not None else 'sim'}"):
        cards = st.columns(4 if expected is not None else 3)
        cards[0].metric("Patrol units", len(cg.patrol_cells()), border=True, icon=":material/shield:")
        cards[1].metric("Worst reachable High cost", f"{maximum:.2f}" if maximum is not None else "N/A", border=True,
                        icon=":material/route:")
        cards[2].metric("Unreachable High cells", unreachable, border=True, icon=":material/block:")
        if expected is not None:
            cards[3].metric("Expected risk covered", f"{expected:.1f}", border=True, icon=":material/radar:")
    st.caption("Response costs use graph cost units.")


def coverage_frame(cg, assets, rows, radius):
    actual = rows.set_index("cell")["next_count"].dropna().to_dict()
    if not actual:
        return None
    patrols = cg.patrol_cells()
    k = len(patrols)
    last = {cell: node["count"] for cell, node in cg.G.nodes(data=True)}
    shares = [
        coverage_share(cg, patrols, radius, actual),
        random_baseline(cg, k, radius, actual),
        coverage_share(cg, top_k_cells(last, k), radius, actual),
        coverage_share(cg, top_k_cells(assets.history, k), radius, actual),
    ]
    return pd.DataFrame({"Strategy": STRATEGIES, "Observed incidents covered": shares})


def coverage_chart(comparison):
    data = comparison.assign(model=[True] + [False] * (len(comparison) - 1),
                             label=comparison["Observed incidents covered"].map("{:.1%}".format))
    order = data["Strategy"].tolist()
    bars = alt.Chart(data).mark_bar(cornerRadiusEnd=6, height=24).encode(
        x=alt.X("Observed incidents covered:Q", title="Share of next week's real incidents inside covered cells",
                axis=alt.Axis(format="%")),
        y=alt.Y("Strategy:N", sort=order, title=None, axis=alt.Axis(labelLimit=230)),
        color=alt.condition(alt.datum.model, alt.value("#FFDB91"), alt.value("#82A6DC")),
        tooltip=[alt.Tooltip("Strategy:N"), alt.Tooltip("Observed incidents covered:Q", format=".1%")])
    text = bars.mark_text(align="left", dx=6, fontWeight=700, color="#FFF5DD").encode(text="label:N")
    return (bars + text).properties(height=48 * len(data) + 30)


def roster_html(cg, assets):
    items = []
    for unit, cell in enumerate(cg.patrol_cells(), start=1):
        node = cg.G.nodes[cell]
        items.append(
            f'<li><span class="ss-unit">{unit}</span><div class="ss-rank__body"><div class="ss-rank__name">'
            f'{esc(area_name(assets, node["community_area"]))}</div><div class="ss-mono ss-rank__cell">{esc(cell)}'
            f'</div></div>{risk_chip(node["risk_level"], LEVEL_NAMES[node["risk_level"]])}</li>')
    return f'<ol class="ss-rank-list ss-roster">{"".join(items)}</ol>'


PRESETS = {"5 units · 1 hop": ("5", "1"), "10 units · 1 hop": ("10", "1"), "20 units · 2 hops": ("20", "2")}


def apply_preset(units, radius):
    st.session_state["allocation_units"] = units
    st.session_state["allocation_radius"] = radius


def allocation(cg, assets, origin):
    header("Patrol Allocation", origin=origin)
    with st.container(key="glass_alloc_controls"):
        section("Historical allocation demonstration",
                "Simulated placements use the displayed historical classifier target. Coverage is not evidence of crime prevention.")
        units, distance, action = st.columns([1, 1, 0.8], vertical_alignment="bottom")
        units_text = units.text_input("Patrol units", "10", key="allocation_units", help="Whole number from 1 to 20")
        radius_text = distance.text_input("Coverage radius in hops", "1", key="allocation_radius",
                                          help="1 to 3 hops; 1 hop ≈ 0.8 km between cell centers")
        run = action.button("Run allocation", type="primary", icon=":material/shield:", width="stretch")
        preset_cols = st.columns([0.6, 1, 1, 1, 2.2], vertical_alignment="center")
        preset_cols[0].html('<div class="ss-preset-label">Quick presets</div>')
        for col, (label, values) in zip(preset_cols[1:], PRESETS.items()):
            col.button(label, key=f"preset_{label}", on_click=apply_preset, args=values, width="stretch")
    if run:
        k, radius = validate_units(units_text), validate_radius(radius_text)
        forecast(cg, assets, origin)
        with st.spinner("Optimizing coverage…"):
            selected = local_search(cg, greedy_allocate(cg, k, radius), radius)
        cg.set_patrols(selected, radius=radius)
        cg.log(0, f"Placed {len(selected)} patrol units at radius {radius} for origin {origin.date()}")
        st.toast(f"Deployment updated · {len(selected)} units", icon=":material/shield:")

    rows = forecast(cg, assets, origin)
    if not cg.patrol_cells():
        empty_state("No deployment yet", "Choose units and a radius, then run the allocation. Safe Sector picks the "
                                         "cells that cover the most predicted risk.")
        st.info("Choose 1 to 20 units and a radius of 1 to 3 hops, then run allocation.")
        return
    radius = cg.G.graph["patrol_radius"]
    expected = objective(cg, cg.patrol_cells(), radius)
    response_metrics(cg, expected)
    st.caption(f"Radius {radius} hops · Expected risk covered {expected:.1f}")

    map_col, roster_col = st.columns([2.3, 1], gap="medium")
    with map_col:
        show_map(cg, assets, coverage=True, key="allocation-map", height=560,
                 title="Deployment map", selectable=True)
    with roster_col.container(key="glass_roster"):
        section("Deployment roster", f"{len(cg.patrol_cells())} units · {radius}-hop coverage")
        st.html(roster_html(cg, assets))

    comparison = coverage_frame(cg, assets, rows, radius)
    with st.container(key="glass_coverage"):
        if comparison is None:
            section("Observed coverage", "Compared with random and hotspot placements")
            st.info("Coverage is unavailable for this forecast because the target week's counts are missing.")
        else:
            st.subheader("Observed coverage comparison")
            model, rand = comparison["Observed incidents covered"].iloc[:2]
            st.html(chips_html([chip(f"Model covers {model:.1%} of real incidents", "violet", dot=True),
                                chip(f"{model / rand:.1f}× random placement", "cyan")]))
            explained_chart(coverage_chart(comparison), theme=None, alt="Observed coverage by placement strategy")
            st.dataframe(comparison, hide_index=True, column_config={
                "Observed incidents covered": st.column_config.NumberColumn(format="percent")
            })

    locations = []
    for unit, cell in enumerate(cg.patrol_cells(), start=1):
        node = cg.G.nodes[cell]
        locations.append({"H3 cell": cell, "Community area": area_name(assets, node["community_area"]),
                          "Latitude": node["lat"], "Longitude": node["lng"],
                          "Risk level": LEVEL_NAMES[node["risk_level"]], "High probability": node["p"][2]})
    plan = pd.DataFrame(locations)
    with st.expander("Patrol locations", icon=":material/location_on:"):
        st.dataframe(plan, hide_index=True, column_config={
            "Latitude": st.column_config.NumberColumn(format="%.6f"),
            "Longitude": st.column_config.NumberColumn(format="%.6f"),
            "High probability": st.column_config.ProgressColumn(format="percent", min_value=0, max_value=1),
        })
    st.download_button("Download patrol plan (CSV)",
                       plan.rename_axis("Unit").reset_index().assign(Unit=lambda d: d["Unit"] + 1)
                       .to_csv(index=False).encode("utf-8"),
                       file_name=f"safe_sector_patrol_plan_{origin + WEEK:%Y-%m-%d}.csv", mime="text/csv",
                       icon=":material/download:")


STRATEGY_COLORS = ["#FFDB91", "#82A6DC", "#E9BA6A", "#51C78E"]


def coverage_timeline(result):
    """Replay coverage: gradient model line + area, baselines, hover rule with all four values."""
    wide = result[["origin_week", *COVERAGE_COLUMNS]].copy()
    wide["origin_week"] = pd.to_datetime(wide["origin_week"])
    long = wide.melt("origin_week", var_name="key", value_name="covered")
    long["Strategy"] = long["key"].map(dict(zip(COVERAGE_COLUMNS, STRATEGIES)))
    x = alt.X("origin_week:T", title="Forecast origin week", axis=alt.Axis(format="%d %b", labelAngle=0))
    y = alt.Y("covered:Q", title="Observed incidents covered", axis=alt.Axis(format="%"))
    color = alt.Color("Strategy:N", scale=alt.Scale(domain=STRATEGIES, range=STRATEGY_COLORS),
                      legend=alt.Legend(orient="top", title=None, columns=4, labelLimit=220))
    model = long.loc[long["key"].eq(COVERAGE_COLUMNS[0])]
    area = alt.Chart(model).mark_area(
        interpolate="monotone",
        color=alt.Gradient(gradient="linear", x1=1, x2=1, y1=1, y2=0,
                           stops=[alt.GradientStop(color="rgba(246,198,91,0)", offset=0),
                                  alt.GradientStop(color="rgba(246,198,91,0.24)", offset=1)])).encode(x=x, y=y)
    lines = alt.Chart(long).mark_line(interpolate="monotone", strokeWidth=2).encode(
        x=x, y=y, color=color,
        strokeDash=alt.StrokeDash("Strategy:N", scale=alt.Scale(domain=STRATEGIES,
            range=[[1, 0], [6, 4], [2, 4], [8, 3, 2, 3]]), legend=None))
    model_line = alt.Chart(model).mark_line(
        interpolate="monotone", strokeWidth=3.5,
        stroke=alt.Gradient(gradient="linear", x1=0, x2=1, y1=0, y2=0,
                            stops=[alt.GradientStop(color="#FFDB91", offset=0),
                                   alt.GradientStop(color="#FFDB91", offset=1)])).encode(x=x, y=y)
    hover = alt.selection_point(name="week", fields=["origin_week"], nearest=True, on="pointerover",
                                clear="pointerout", empty=False)
    rule = alt.Chart(wide).mark_rule(color="rgba(255,255,255,0.35)", strokeWidth=1.2).encode(
        x="origin_week:T",
        opacity=alt.condition(hover, alt.value(1), alt.value(0)),
        tooltip=[alt.Tooltip("origin_week:T", title="Origin", format="%d %b %Y")] +
                [alt.Tooltip(f"{key}:Q", title=name, format=".1%") for key, name in zip(COVERAGE_COLUMNS, STRATEGIES)],
    ).add_params(hover)
    points = alt.Chart(long).mark_circle(size=70, stroke="#101624", strokeWidth=1.5).encode(
        x=x, y=y, color=alt.Color("Strategy:N", scale=alt.Scale(domain=STRATEGIES, range=STRATEGY_COLORS), legend=None),
        opacity=alt.condition(hover, alt.value(1), alt.value(0)))
    return (area + lines + model_line + rule + points).properties(height=340)


def moves_chart(result):
    data = result[["origin_week", "patrol_moves"]].copy()
    data["origin_week"] = pd.to_datetime(data["origin_week"])
    return alt.Chart(data).mark_bar(cornerRadiusEnd=4, size=14, color="#82A6DC").encode(
        x=alt.X("origin_week:T", title=None, axis=alt.Axis(format="%d %b", labelAngle=0)),
        y=alt.Y("patrol_moves:Q", title="Units moved", axis=alt.Axis(tickMinStep=1)),
        tooltip=[alt.Tooltip("origin_week:T", title="Origin", format="%d %b %Y"),
                 alt.Tooltip("patrol_moves:Q", title="Units moved")]).properties(height=200)


def clear_simulation():
    st.session_state.pop("simulation_result", None)


REPLAY_STEPS = [("query_stats", "Forecast", "LightGBM predicts every cell"),
                ("shield", "Allocate", "Greedy + local search places units"),
                ("visibility", "Reveal", "Real incidents for the week appear"),
                ("scoreboard", "Score", "Coverage vs. three baselines")]


def simulation(cg, assets):
    header("Simulation")
    with st.container(key="glass_sim_controls"):
        section("Replay held-out weeks", "Each step repeats the full weekly loop on the shared city graph")
        fields = st.columns([1, 1, 1, 0.9], vertical_alignment="bottom")
        steps_text = fields[0].text_input("Replay weeks", "12", key="simulation_steps", help="1 to 20 test weeks")
        units_text = fields[1].text_input("Patrol units", "10", key="simulation_units")
        radius_text = fields[2].text_input("Coverage radius in hops", "1", key="simulation_radius")
        run = fields[3].button("Run simulation", type="primary", icon=":material/play_arrow:", width="stretch")
        loop = "".join(f'<div class="ss-loop__step"><span class="ss-loop__icon">{icon}</span><div><b>{title}</b>'
                       f'<small>{text}</small></div></div>' for icon, title, text in REPLAY_STEPS)
        st.html(f'<div class="ss-loop">{loop}</div>')
    if run:
        steps = validate_steps(steps_text)
        k, radius = validate_units(units_text), validate_radius(radius_text)
        weeks = default_weeks(assets.table, steps)
        with st.container(key="glass_sim_live"):
            st.html(chips_html([chip("LIVE", "danger", dot=True), chip(f"{steps} weeks · {k} units · {radius}-hop")]))
            progress = st.progress(0, text="Starting the held-out replay")
            live = st.empty()

            def show_step(step):
                progress.progress(step / steps, text=f"Week {step} of {steps} · origin "
                                                     f"{pd.Timestamp(weeks[step - 1]):%d %b %Y}")
                live.code("\n".join(cg.events[-8:]), language=None)

            result = run_simulation(cg, assets.model, assets.features, assets.table, weeks, k, radius,
                                    assets.history, on_step=show_step)
        st.session_state["simulation_result"] = result
        st.session_state["origin_after_replay"] = pd.Timestamp(result["origin_week"].iloc[-1])
        st.rerun()
    result = st.session_state.get("simulation_result")
    if result is None:
        empty_state("No replay yet", "Replay up to 20 held-out test weeks. Each week Safe Sector forecasts, places "
                                     "patrols, then reveals the real incidents and scores the plan.")
        st.info("Replay up to 20 test weeks to see coverage and patrol movements.")
        from src.upgrade.resource_sim import render as render_resources
        render_resources()
        return

    st.caption(f"Historical replay target weeks: {result['target_week'].iloc[0]}–{result['target_week'].iloc[-1]} (week starts).")
    means = result[COVERAGE_COLUMNS].mean()
    best_name, best_value = max(zip(STRATEGIES[1:], means.iloc[1:]), key=lambda item: item[1])
    tiles([
        stat_tile("Avg coverage · model", f"{means.iloc[0]:.1%}", f"{len(result)} replayed weeks", "violet", "shield"),
        stat_tile("Best baseline", f"{best_value:.1%}", esc(best_name), "med", "leaderboard"),
        stat_tile("Uplift vs random", f"{means.iloc[0] / means.iloc[1]:.1f}×", "model ÷ random placement", "low",
                  "trending_up"),
        stat_tile("Patrol moves", f"{int(result['patrol_moves'].sum())}", "units relocated between weeks", "cyan",
                  "swap_horiz"),
    ])
    with st.container(key="glass_sim_chart"):
        st.subheader("Coverage by forecast origin")
        explained_chart(coverage_timeline(result), theme=None, alt="Weekly observed coverage by strategy")
    moves_col, cost_col = st.columns([1, 1.7], gap="medium")
    with moves_col.container(key="glass_sim_moves"):
        section("Patrol movement", "Units relocated at each replay step")
        explained_chart(moves_chart(result), theme=None, alt="Units moved per replay week")
    with cost_col.container(key="glass_sim_costs"):
        if cg.patrol_cells():
            st.subheader("Current graph response costs")
            response_metrics(cg)
    with st.container(key="glass_sim_log"):
        st.subheader("Live event log")
        st.html(chips_html([chip("forecast updated", "violet"), chip("edge costs", "cyan"),
                            chip("patrol unit placed / moved", "low"), chip("actual incidents revealed", "med")]))
        st.code("\n".join(cg.events), language=None, height=320)
    with st.expander("Weekly coverage and response-cost table"):
        st.dataframe(result, hide_index=True,
                     column_config={c: st.column_config.NumberColumn(format="percent") for c in COVERAGE_COLUMNS})
    st.button("Clear results", key="clear_replay", icon=":material/restart_alt:", on_click=clear_simulation)
    from src.upgrade.resource_sim import render as render_resources
    render_resources()


def metrics_table(assets):
    results = []
    for split, values in (("Validation", assets.validation), ("Test", assets.test)):
        for name, label in MODEL_NAMES.items():
            if name in values:
                metric = values[name]
                results.append({"Split": split, "Model": label, "Macro-F1": metric["macro_f1"],
                                "Accuracy": metric["accuracy"], "Ordinal MAE": metric["ordinal_mae"],
                                "Severe error rate": metric["severe_error_rate"]})
    return pd.DataFrame(results)


def model_comparison_chart(results):
    data = results.assign(label=results["Macro-F1"].map("{:.3f}".format), floor=0.5)
    order = list(MODEL_NAMES.values())
    base = alt.Chart(data).encode(
        x=alt.X("Model:N", sort=order, title=None, axis=alt.Axis(labelAngle=0)),
        xOffset=alt.XOffset("Split:N", sort=["Validation", "Test"]),
        y=alt.Y("Macro-F1:Q", scale=alt.Scale(domain=[0.5, 0.68], zero=False),
                title="Macro-F1 (axis starts at 0.5)", axis=alt.Axis(format=".2f", tickCount=5)),
        color=alt.Color("Split:N", sort=["Validation", "Test"],
                        scale=alt.Scale(range=["#FFDB91", "#82A6DC"]), legend=alt.Legend(orient="top", title=None)),
        tooltip=["Split:N", "Model:N", alt.Tooltip("Macro-F1:Q", format=".4f")])
    bars = base.mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6, size=34).encode(y2="floor:Q")
    text = base.mark_text(dy=-9, fontWeight=700, color="#FFF5DD").encode(text="label:N")
    return (bars + text).properties(height=300)


def class_performance_chart(test):
    rows = [{"Class": label, "Metric": metric, "value": test[metric.lower()][label]}
            for label in LEVEL_NAMES for metric in ("Precision", "Recall")]
    data = pd.DataFrame(rows)
    data["label"] = data["value"].map("{:.1%}".format)
    data["color"] = [RISK_COLORS[LEVEL_NAMES.index(c)] for c in data["Class"]]
    bars = alt.Chart(data).mark_bar(cornerRadiusEnd=5, height=16).encode(
        y=alt.Y("Class:N", sort=LEVEL_NAMES, title=None),
        yOffset=alt.YOffset("Metric:N", sort=["Precision", "Recall"]),
        x=alt.X("value:Q", title=None, axis=alt.Axis(format="%"), scale=alt.Scale(domain=[0, 1])),
        color=alt.Color("color:N", scale=None, legend=None),
        opacity=alt.Opacity("Metric:N", sort=["Precision", "Recall"], scale=alt.Scale(range=[1, 0.55]),
                            legend=alt.Legend(orient="top", title="Solid = precision, faded = recall")),
        tooltip=["Class:N", "Metric:N", alt.Tooltip("value:Q", format=".1%")])
    text = bars.mark_text(align="left", dx=5, fontWeight=600, color="#FFF5DD").encode(text="label:N")
    return (bars + text).properties(height=250)


def confusion_heatmap(matrix):
    rows = [{"True": f"True {t}", "Predicted": f"Predicted {p}", "count": matrix[i][j], "diag": i == j}
            for i, t in enumerate(LEVEL_NAMES) for j, p in enumerate(LEVEL_NAMES)]
    data = pd.DataFrame(rows)
    data["share"] = data["count"] / data.groupby("True")["count"].transform("sum")
    data["label"] = data.apply(lambda r: f"{r['count']:,}", axis=1)
    data["pct"] = data["share"].map("{:.0%} of row".format)
    x = alt.X("Predicted:N", sort=[f"Predicted {p}" for p in LEVEL_NAMES], title=None,
              axis=alt.Axis(orient="top", labelAngle=0))
    y = alt.Y("True:N", sort=[f"True {t}" for t in LEVEL_NAMES], title=None)
    cells = alt.Chart(data).mark_rect(cornerRadius=8, stroke="#101624", strokeWidth=3).encode(
        x=x, y=y,
        color=alt.Color("share:Q", legend=None,
                        scale=alt.Scale(domain=[0, 0.5, 0.8], range=["#192334", "#594326", "#82A6DC"])),
        tooltip=["True:N", "Predicted:N", alt.Tooltip("count:Q", format=","), alt.Tooltip("share:Q", format=".1%")])
    outline = alt.Chart(data.loc[data["diag"]]).mark_rect(cornerRadius=8, fill=None, stroke="#FFFFFF",
                                                         strokeWidth=1.5, strokeOpacity=0.6).encode(x=x, y=y)
    count = alt.Chart(data).mark_text(fontSize=17, fontWeight=700, font="Sora", dy=-7, color="#FFFFFF").encode(
        x=x, y=y, text="label:N")
    pct = alt.Chart(data).mark_text(fontSize=11, dy=12, color="#FFF5DD").encode(x=x, y=y, text="pct:N")
    return (cells + outline + count + pct).properties(height=270)


def importance_chart(importance, n=15):
    data = importance.sort_values("gain", ascending=False).head(n).copy()
    data["Feature"] = data["feature"].map(friendly)
    data["share"] = data["gain"] / importance["gain"].sum()
    data["label"] = data["share"].map("{:.1%}".format)
    bars = alt.Chart(data).mark_bar(cornerRadiusEnd=5, height=16).encode(
        x=alt.X("share:Q", title="Share of total split gain", axis=alt.Axis(format="%")),
        y=alt.Y("Feature:N", sort="-x", title=None, axis=alt.Axis(labelLimit=240)),
        color=alt.Color("share:Q", legend=None, scale=alt.Scale(range=["#594326", "#82A6DC"])),
        tooltip=["Feature:N", alt.Tooltip("feature:N", title="Model input"), alt.Tooltip("share:Q", format=".2%")])
    text = bars.mark_text(align="left", dx=5, fontWeight=600, color="#FFF5DD").encode(text="label:N")
    return (bars + text).properties(height=26 * len(data) + 20)


def cluster_error_chart(errors, names):
    data = errors.assign(name=errors["cluster"].map(lambda c: f"{c} · {names.get(c, c)}"))
    bars = alt.Chart(data).mark_bar(cornerRadiusEnd=5, height=18).encode(
        x=alt.X("ordinal_mae:Q", title="Mean ordinal error (lower is better)"),
        y=alt.Y("name:N", sort="-x", title=None, axis=alt.Axis(labelLimit=260)),
        color=alt.Color("ordinal_mae:Q", legend=None, scale=alt.Scale(range=["#51C78E", "#E9BA6A", "#EE7388"])),
        tooltip=[alt.Tooltip("name:N", title="Cluster"), alt.Tooltip("rows:Q", title="Test rows", format=","),
                 alt.Tooltip("accuracy:Q", format=".1%"), alt.Tooltip("ordinal_mae:Q", format=".3f")])
    text = bars.mark_text(align="left", dx=5, fontWeight=600, color="#FFF5DD").encode(
        text=alt.Text("ordinal_mae:Q", format=".3f"))
    return (bars + text).properties(height=36 * len(data) + 20)


def replay_chart(replay):
    return coverage_timeline(replay).properties(height=300)


def model_evaluation(assets):
    from src.upgrade.verification import render as render_verification
    render_verification()
    from src.upgrade.calibration import render as render_calibration
    from src.upgrade.drift import render as render_drift
    render_calibration()
    render_drift()
    from src.upgrade.context import render_comparison
    from src.upgrade.assistant import render_evaluation
    with st.expander("Contextual model comparison"):
        render_comparison()
    render_evaluation()
    test_weeks = next(row["weeks"] for row in assets.metadata["splits"] if row["split"] == "test")
    header("Model Evaluation", chips=[chip(f"Test year · {test_weeks} weeks", "cyan", dot=True),
                                      chip("Chosen on validation, scored once on test")])
    test = assets.test["lightgbm"]
    baseline = assets.test["baseline_last_week_level"]
    with st.container(key="kpis_eval"):
        cards = st.columns(4)
        cards[0].metric("Test macro-F1", f"{test['macro_f1']:.4f}",
                        f"{(test['macro_f1'] - baseline['macro_f1']) * 100:+.2f} pts", delta_description="vs. baseline",
                        icon=":material/insights:", height=160)
        cards[1].metric("Accuracy", f"{test['accuracy']:.2%}",
                        f"{(test['accuracy'] - baseline['accuracy']) * 100:+.2f} pts", icon=":material/target:",
                        height=160)
        cards[2].metric("Ordinal MAE", f"{test['ordinal_mae']:.3f}",
                        f"{test['ordinal_mae'] - baseline['ordinal_mae']:+.3f} (lower is better)", delta_color="inverse",
                        icon=":material/straighten:", height=160)
        cards[3].metric("Severe errors (Low↔High)", f"{test['severe_error_rate']:.2%}",
                        f"{(test['severe_error_rate'] - baseline['severe_error_rate']) * 100:+.2f} pts",
                        delta_color="inverse", icon=":material/warning:", height=160)

    results = metrics_table(assets)
    with st.container(key="glass_eval_models"):
        section("Model comparison", "Macro-F1 for each model on validation (tuning) and test (final score)")
        explained_chart(model_comparison_chart(results), theme=None, alt="Macro-F1 by model and split")
        st.dataframe(results, hide_index=True, column_config={
            "Macro-F1": st.column_config.NumberColumn(format="%.4f"),
            "Accuracy": st.column_config.NumberColumn(format="percent"),
            "Ordinal MAE": st.column_config.NumberColumn(format="%.4f"),
            "Severe error rate": st.column_config.NumberColumn(format="percent"),
        })

    metrics_col, matrix_col = st.columns(2, gap="medium")
    with metrics_col.container(key="glass_eval_classes"):
        st.subheader("Held-out class performance")
        explained_chart(class_performance_chart(test), theme=None, alt="Precision and recall by class")
        hardest = min(LEVEL_NAMES, key=lambda label: test["recall"][label])
        st.html(f'<p class="ss-lead"><b>{hardest}</b> is the hardest class (recall {test["recall"][hardest]:.1%}): '
                'it sits between two neighbors and is often confused with them.</p>')
        with st.expander("Show table"):
            st.dataframe(pd.DataFrame({"Precision": test["precision"], "Recall": test["recall"]}),
                         column_config={"Precision": st.column_config.NumberColumn(format="percent"),
                                        "Recall": st.column_config.NumberColumn(format="percent")})
    with matrix_col.container(key="glass_eval_matrix"):
        st.subheader("Test confusion matrix")
        explained_chart(confusion_heatmap(test["confusion_matrix_rows_true_cols_pred"]), theme=None,
                        alt="Confusion matrix heatmap for the test year")
        with st.expander("Show matrix table"):
            st.dataframe(pd.DataFrame(test["confusion_matrix_rows_true_cols_pred"],
                                      index=[f"True {label}" for label in LEVEL_NAMES],
                                      columns=[f"Predicted {label}" for label in LEVEL_NAMES]))

    importance = pd.read_csv(REPORTS / "feature_importance.csv")
    with st.container(key="glass_eval_importance"):
        section("Feature importance", "What LightGBM relies on most, measured by total split gain")
        explained_chart(importance_chart(importance), theme=None, alt="Top features by split gain")
        with st.expander("Feature importance"):
            st.dataframe(importance, hide_index=True)

    errors = pd.read_csv(REPORTS / "error_by_cluster.csv")
    worst = pd.read_csv(REPORTS / "worst_cells.csv")
    areas = assets.static.set_index("cell")["community_area"]
    worst.insert(1, "Community area", worst["cell"].map(lambda c: area_name(assets, areas[c]) if c in areas else ""))
    err_col, worst_col = st.columns([1.2, 1], gap="medium")
    with err_col.container(key="glass_eval_errors"):
        section("Errors by cluster", "Where the model struggles, by neighborhood type")
        explained_chart(cluster_error_chart(errors, assets.cluster_names), theme=None, alt="Ordinal error by cluster")
        with st.expander("Errors by cluster"):
            st.dataframe(errors, hide_index=True)
    with worst_col.container(key="glass_eval_worst"):
        section("Highest-error cells", "Cells with the largest mean ordinal error over the test year")
        st.dataframe(worst, hide_index=True, column_config={
            "accuracy": st.column_config.NumberColumn("Accuracy", format="percent"),
            "ordinal_mae": st.column_config.ProgressColumn("Ordinal MAE", min_value=0, max_value=2, format="%.3f"),
            "severe_error_rate": st.column_config.NumberColumn("Severe errors", format="percent"),
        })

    replay = test_year_replay()
    with st.expander("Patrol coverage across the test year", icon=":material/shield:"):
        st.caption(f"{len(replay)} held-out weeks · {replay['patrol_units'].iloc[0]} units · "
                   f"{replay['radius'].iloc[0]}-hop coverage")
        explained_chart(replay_chart(replay), theme=None, alt="Weekly coverage across the test year")
        comparison = pd.DataFrame({"Strategy": STRATEGIES, "Mean observed coverage": replay[COVERAGE_COLUMNS].mean()})
        st.dataframe(comparison, hide_index=True, column_config={
            "Mean observed coverage": st.column_config.NumberColumn(format="percent")
        })
    st.download_button("Download metrics (JSON)",
                       json.dumps({"validation": assets.validation, "test": assets.test}, indent=2).encode("utf-8"),
                       file_name="safe_sector_metrics.json", mime="application/json", icon=":material/download:")


SPLIT_CHIPS = {"unlabeled": ("Final export · outcome absent in snapshot", "violet"), "test": ("Held-out test week", "cyan"),
               "val": ("Validation week", "neutral"), "train": ("Training week", "neutral")}


def week_split(assets, origin):
    return assets.table.loc[assets.table["week_start"].eq(origin), "split"].iloc[0]


def render_aggregate_sidebar(side, mode):
    from src.upgrade import forecast as f
    from src.upgrade.temporal import context, reconcile
    try:
        series = f.weekly_series()
        bundle = _upgrade_forecast_bundle((f.MODEL_MANIFEST_PATH.stat().st_mtime_ns, f.MODEL_PATH.stat().st_mtime_ns, f.MODEL_PATH.stat().st_size))
        ctx = context(series, bundle)
        chosen = reconcile(st.session_state, ctx)
        if mode == "Future Forecasting":
            with side.container(key="glass_future_week"):
                st.markdown("**Future aggregate forecasting**")
                st.caption(f"Current Chicago date: {ctx['current_chicago_date']} · Latest complete observed week: {ctx['origin']}–{ctx['observed_through']}")
                st.caption(f"Forecast origin: {ctx['origin']} · Model: {ctx['model_version']} · Snapshot: {ctx['snapshot_id']}")
                if chosen:
                    value = st.date_input("Forecast target date", min_value=date.fromisoformat(ctx['earliest_supported_date']),
                                          max_value=date.fromisoformat(ctx['latest_supported_date']), key="upgrade_forecast_target",
                                          help="Monday–Sunday weeks; eight horizons from the observed origin. Unsupported dates are disabled.")
                    chosen = value.isoformat()
                    st.session_state["upgrade_target_date"] = chosen
                else:
                    st.warning(f"No future week remains within eight horizons. Last supported end: {ctx['latest_supported_date']}. Refresh complete observations; dates cannot be extended without evidence.")
        if chosen:
            result = f.forecast_for_date(chosen, series=series, bundle=bundle)
            result['dataset_snapshot_id'] = ctx['snapshot_id']
            st.session_state['upgrade_selected_forecast'] = result
            if mode == "Future Forecasting":
                side.caption(f"Selected date: {chosen} · Target week: {result['target_week']}–{result['target_end']} · Horizon: {result['horizon']} of 8 · Available")
                from src.upgrade.data_sync import STATUS
                attempt = json.loads(STATUS.read_text()) if STATUS.exists() else {}
                fresh = f.freshness_summary(series, attempt_status=attempt)
                from src.upgrade.sync_job import JOB_STATUS
                if JOB_STATUS.exists():
                    job_status = json.loads(JOB_STATUS.read_text())
                    if job_status.get('status') in {'partial', 'failed'}:
                        side.warning(f"Latest synchronization job: {job_status['status']}. "
                                     f"{job_status.get('error') or job_status.get('steps')}. Last valid data remains available.")
                side.caption(f"Last successful sync: {fresh['last_successful_sync_utc'] or 'Unavailable'} · Status: {fresh['sync_status']}")
                if fresh['stale']:
                    side.warning(fresh['warning'])
    except (OSError, ValueError, KeyError, TypeError) as exc:
        st.session_state.pop('upgrade_target_date', None)
        st.session_state.pop('upgrade_report_output', None)
        st.session_state.pop('upgrade_selected_forecast', None)
        side.warning(f"Aggregate forecasting unavailable: {exc}")


def sidebar(cg, assets):
    """Brand, navigation, forecast-week card, cost multipliers and footer."""
    side = st.sidebar
    side.html(
        f'<div class="ss-brand"><div class="ss-brand__logo"><img src="{asset_uri("logo.svg")}" alt=""></div>'
        '<div><div class="ss-brand__name">Safe Sector</div>'
        '<div class="ss-brand__tag">Chicago patrol intelligence</div></div></div>'
        '<div class="ss-status"><i></i>Model ready · LightGBM</div>'
    )
    side.html('<div class="ss-side-label">Workspace</div>')
    page = side.radio("Workspace", PAGES, format_func=lambda name: f":material/{NAV_LABELS[name]}: {name}",
                      label_visibility="collapsed", width="stretch", key="page")

    weeks = sorted(pd.Timestamp(week) for week in assets.table["week_start"].unique())
    pending = st.session_state.pop("origin_after_replay", None)
    previous = st.session_state.get("origin_week", st.session_state.get("upgrade_replay_origin", weeks[-1]))
    st.session_state["upgrade_replay_origin"] = pending if pending is not None else previous
    with side.expander("Forecasting and historical", expanded=False, icon=":material/date_range:") as forecast_controls:
        mode = forecast_controls.radio("Forecasting mode", ["Future Forecasting", "Historical Replay"], key="upgrade_forecast_mode")
        origin = st.session_state["upgrade_replay_origin"]
        if mode == "Historical Replay":
            forecast_controls.html('<div class="ss-side-label">Historical classification</div>')
            with forecast_controls.container(key="glass_week"):
                if "origin_week" not in st.session_state:
                    st.session_state["origin_week"] = origin
                elif pending is not None:
                    st.session_state["origin_week"] = pending
                origin = st.selectbox("Origin week", weeks, format_func=lambda week: f"{week:%d %b %Y}", key="origin_week")
                st.session_state["upgrade_replay_origin"] = origin
                label, tone = SPLIT_CHIPS.get(week_split(assets, origin), ("Forecast week", "neutral"))
                st.html(f'<div class="ss-week-note">Historical classifier target <b>{origin + WEEK:%d %b %Y}</b>'
                        f'{chips_html([chip(label, tone, dot=True)])}</div>')
        render_aggregate_sidebar(forecast_controls, mode)

    side.html('<div class="ss-side-label">Response costs</div>')
    with side.expander("Response cost multipliers", icon=":material/tune:"):
        med = st.slider("Medium multiplier", 1.0, 3.0, float(MULTIPLIERS[1]), 0.05)
        high = st.slider("High multiplier", 1.0, 3.0, float(MULTIPLIERS[2]), 0.05)
        if high < med:
            st.caption(f"Effective High multiplier is {med:.2f}.")
        proposed = {0: 1.0, 1: med, 2: max(high, med)}
        if cg.mult != proposed:
            cg.set_multipliers(proposed)
            cg.log(0, f"Response cost multipliers updated to Medium ×{med:.2f}, High ×{proposed[2]:.2f}")
        legend = "".join(f'<span><i style="--swatch:{RISK_COLORS[level]}"></i>{LEVEL_NAMES[level]} ×{proposed[level]:.2f}</span>'
                         for level in range(len(LEVEL_NAMES)))
        st.html(f'<div class="ss-mult-legend">{legend}</div>'
                '<div class="ss-side-help">Entering a riskier cell costs more travel time on the shared graph.</div>')

    side.html('<div class="ss-side-footer">AI2002 · FAST-NUCES · Fall 2026<br>'
              'Data: City of Chicago Data Portal, OpenStreetMap</div>')
    return page, origin, weeks


def topbar(assets, page, origin, weeks):
    """Breadcrumb and live status chips shown above every page."""
    data_end = (weeks[-1] + WEEK - pd.Timedelta(1, unit="D")).strftime("%d %b %Y")
    chips = [
        chip(f"Historical classifier data through {data_end}"),
        chip(f"LightGBM · macro-F1 {assets.test['lightgbm']['macro_f1']:.3f}", "violet"),
        chip(f"{assets.metadata['grid_cells']:,} H3 cells"),
        chip(f"Classifier target {origin + WEEK:%d %b %Y}", "cyan", dot=True),
    ]
    with st.container(key="glass_topbar"):
        st.html(f'<div class="ss-topbar"><div class="ss-crumbs"><img src="{asset_uri("logo.svg")}" alt="">'
                f'Safe Sector <span>/</span> <b>{esc(page)}</b></div>{chips_html(chips)}</div>')


def main():
    st.set_page_config(page_title="Safe Sector · Chicago patrol planning", page_icon=str(ROOT / "assets" / "logo.svg"),
                       layout="wide", initial_sidebar_state="auto")
    inject_css()
    altair_theme()
    try:
        revision = asset_revision()
        assets = load_assets(revision)
    except (OSError, ValueError) as exc:
        st.error(f"Could not load the deployment data. {exc}")
        return
    if st.session_state.get("city_revision") != revision:
        st.session_state["cg"] = CityGraph(assets.static)
        st.session_state["city_revision"] = revision
    cg = st.session_state["cg"]

    if not st.session_state.get("shared_origin_loaded"):
        shared_origin = st.query_params.get("origin")
        if shared_origin:
            available = assets.table.week_start.drop_duplicates()
            matching = available.loc[available.dt.strftime("%Y-%m-%d").eq(shared_origin)]
            if len(matching):
                st.session_state["origin_week"] = matching.iloc[0]
        st.session_state["shared_origin_loaded"] = True
    page, origin, weeks = sidebar(cg, assets)
    topbar(assets, page, origin, weeks)

    # A keyed container per page stops Streamlit reusing one page's layout blocks on another page.
    with st.container(key=f"page_{page.lower().replace(' ', '_')}"):
        render_page(cg, assets, page, origin, weeks)
    if st.toggle("Open planning workspace", key="planning_workspace_open"):
        forecast(cg, assets, origin)
        from src.planning_tools import render
        with st.container(key="planning_workspace"):
            render(cg, assets, origin)


def render_page(cg, assets, page, origin, weeks):
    try:
        origin = validate_week(origin, weeks)
        if page == "Overview":
            overview(cg, assets, origin, origin == weeks[-1])
        elif page == "Risk Map":
            risk_map(cg, assets, origin)
        elif page == "Predict a Cell":
            cell_prediction(cg, assets, origin)
        elif page == "Patrol Allocation":
            allocation(cg, assets, origin)
        elif page == "Simulation":
            simulation(cg, assets)
        elif page == "How It Works":
            methodology.render(assets, header, split_timeline)
            from src.upgrade.assistant import render as render_assistant
            render_assistant()
        else:
            model_evaluation(assets)
    except ValueError as exc:
        st.error(str(exc))


if __name__ == "__main__":
    main()
