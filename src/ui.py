"""Glass design system for the Safe Sector dashboard.

Presentation helpers only: colors, HTML snippets, chart theme and asset loading.
No model, graph or allocation logic lives here.

Naming rule: any container created with a key that starts with ``glass_`` is styled as a frosted-glass
panel by ``.streamlit/dashboard.css`` (Streamlit adds the CSS class ``st-key-<key>``).
"""

import base64
import html
from functools import lru_cache

import altair as alt
import streamlit as st

from src.config import ROOT


ASSETS = ROOT / "assets"
CSS_FILE = ROOT / ".streamlit" / "dashboard.css"

# Risk levels: (name, accent color for text/chips/charts, deeper fill for the dark map)
RISK = {
    0: ("Low", "#51C78E", "#51C78E"),
    1: ("Medium", "#EFB946", "#EFB946"),
    2: ("High", "#EE7388", "#EE7388"),
}
RISK_COLORS = [color for _, color, _ in RISK.values()]
RISK_FILLS = [fill for _, _, fill in RISK.values()]
RISK_TONES = ("low", "med", "high")

BRAND = {
    "violet": "#FFDB91",
    "indigo": "#E9BA6A",
    "cyan": "#82A6DC",
    "rose": "#EE7388",
    "text": "#FFF5DD",
    "text2": "#B8C5D8",
    "text3": "#B8C5D8",
    "slate": "#64748B",
    "bg": "#101624",
}
SERIES = ["#FFDB91", "#82A6DC", "#E9BA6A", "#51C78E", "#EE7388", "#38BDF8"]
CLUSTER_COLORS = ["#FFDB91", "#82A6DC", "#EE7388", "#E9BA6A", "#51C78E", "#60A5FA", "#F97316", "#A3E635"]

FEATURE_LABELS = {
    "cnt_1w": "Incidents last week",
    "cnt_prev": "Incidents 2 weeks ago",
    "sum_4w": "Incidents, last 4 weeks",
    "sum_12w": "Incidents, last 12 weeks",
    "trend": "Short-term trend",
    "level_1w": "Last week's risk level",
    "nbr_cnt_1w": "Neighbors' incidents last week",
    "nbr_sum_4w": "Neighbors' incidents, 4 weeks",
    "city_cnt_1w": "City-wide incidents last week",
    "woy_sin": "Season (week of year, sine)",
    "woy_cos": "Season (week of year, cosine)",
    "pop_density": "Population density",
    "n_school": "Schools",
    "n_hospital": "Hospitals",
    "n_bar": "Bars",
    "n_industrial": "Industrial land",
    "road_km": "Road length",
    "industrial_hops": "Distance to industry",
    **{f"cl_{n}": f"Neighborhood type {n}" for n in range(8)},
}


def esc(value):
    """Escape any data or user text before it goes into HTML."""
    return html.escape(str(value), quote=True)


def friendly(feature):
    return FEATURE_LABELS.get(feature, feature)


@lru_cache(maxsize=16)
def asset_uri(name):
    """Return an asset from ai/assets as a base64 data URI (works offline and on Streamlit Cloud)."""
    data = (ASSETS / name).read_bytes()
    mime = "image/svg+xml" if name.endswith(".svg") else "image/png"
    return f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"


def inject_css():
    """Load the global stylesheet and expose the artwork as CSS variables."""
    st.html(CSS_FILE)
    st.html(
        "<style>:root{"
        f"--ss-hero-img:url('{asset_uri('hero_glass.svg')}');"
        f"--ss-pattern:url('{asset_uri('hex_pattern.svg')}');"
        f"--ss-logo:url('{asset_uri('logo.svg')}');"
        f"--ss-map-background:url('{asset_uri('map_gold_background.png')}');"
        "}</style>"
    )


# ---------------------------------------------------------------- HTML building blocks

def chip(text, tone="neutral", dot=False):
    """A small rounded label. Tones: neutral, violet, cyan, low, med, high, success, warning, danger."""
    marker = '<i class="ss-dot"></i>' if dot else ""
    return f'<span class="ss-chip ss-chip--{tone}">{marker}{esc(text)}</span>'


def chips_html(chips):
    return f'<div class="ss-chips">{"".join(chips)}</div>'


def risk_chip(level, text=None):
    name = RISK[int(level)][0]
    return chip(text or f"{name} risk", RISK_TONES[int(level)], dot=True)


def page_header(eyebrow, title, subtitle=None, chips=None, key="page"):
    """Page heading: eyebrow, the real st.title (tests read it), subtitle and chip row."""
    with st.container(key=f"ss_header_{key}"):
        st.html(f'<div class="ss-eyebrow">{esc(eyebrow)}</div>')
        st.title(title, anchor=False)
        if subtitle:
            st.html(f'<p class="ss-subtitle">{esc(subtitle)}</p>')
        if chips:
            st.html(chips_html(chips))


def section(title, caption=None, eyebrow=None):
    """A decorative section heading (use st.subheader only where tests need it)."""
    top = f'<div class="ss-eyebrow">{esc(eyebrow)}</div>' if eyebrow else ""
    sub = f"<p>{esc(caption)}</p>" if caption else ""
    st.html(f'<div class="ss-section">{top}<h3>{esc(title)}</h3>{sub}</div>')


def glass(key):
    """Return a frosted-glass container. The key must be unique on the page."""
    return st.container(key=f"glass_{key}")


def stat_tile(label, value, sub=None, tone="violet", icon=None):
    """Decorative stat tile (HTML). Never use it for values the tests read through st.metric."""
    icon_html = f'<span class="ss-tile__icon">{icon}</span>' if icon else ""
    sub_html = f'<div class="ss-tile__sub">{sub}</div>' if sub else ""
    return (f'<div class="ss-tile ss-tile--{tone}">{icon_html}<div class="ss-tile__label">{esc(label)}</div>'
            f'<div class="ss-tile__value">{esc(value)}</div>{sub_html}</div>')


def tiles(items, columns=4):
    st.html(f'<div class="ss-tiles" style="--cols:{columns}">{"".join(items)}</div>')


def empty_state(title, text):
    st.html(
        f'<div class="ss-empty"><img src="{asset_uri("empty_state.svg")}" alt="" aria-hidden="true">'
        f"<h4>{esc(title)}</h4><p>{esc(text)}</p></div>"
    )


def callout(text, tone="info", title=None):
    head = f"<strong>{esc(title)}</strong>" if title else ""
    st.html(f'<div class="ss-callout ss-callout--{tone}">{head}<p>{text}</p></div>')


# ---------------------------------------------------------------- charts

_THEME_READY = False


def altair_theme():
    """Register and enable the 'safe_sector' Altair theme (render charts with theme=None)."""
    global _THEME_READY
    if _THEME_READY:
        return

    @alt.theme.register("safe_sector", enable=True)
    def _safe_sector():
        axis = {
            "labelColor": BRAND["text2"], "labelFontSize": 12, "labelFont": "Inter",
            "titleColor": BRAND["text3"], "titleFontSize": 12, "titleFontWeight": 500, "titleFont": "Inter",
            "gridColor": "rgba(255,255,255,0.06)", "domain": False, "tickColor": "rgba(255,255,255,0.12)",
            "tickSize": 4, "labelPadding": 6, "titlePadding": 10,
        }
        return alt.theme.ThemeConfig({
            "config": {
                "background": "transparent",
                "font": "Inter",
                "view": {"stroke": None},
                "axis": axis,
                "legend": {"labelColor": BRAND["text2"], "titleColor": BRAND["text3"], "labelFontSize": 12,
                           "titleFontSize": 12, "symbolType": "circle", "symbolSize": 90, "labelFont": "Inter",
                           "titleFont": "Inter", "orient": "top"},
                "title": {"color": BRAND["text"], "font": "Sora", "fontSize": 15, "anchor": "start"},
                "range": {"category": SERIES},
                "mark": {"color": BRAND["violet"]},
                "bar": {"cornerRadiusEnd": 4},
                "line": {"strokeWidth": 2.5},
                "text": {"color": BRAND["text2"], "font": "Inter"},
                "header": {"labelColor": BRAND["text2"], "titleColor": BRAND["text3"]},
            }
        })

    _THEME_READY = True
