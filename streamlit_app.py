# SPDX-License-Identifier: AGPL-3.0-or-later
"""Streamlit host for ASES Cost Manager.

The whole app is the self-contained page index.html; this file only serves it
inside Streamlit so it can run on Streamlit Community Cloud.
"""
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="ASES Cost Manager",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items={
        "Get help": "https://github.com/davesep77/ASES-Cost-Manager",
        "Report a Bug": "https://github.com/davesep77/ASES-Cost-Manager/issues",
        "About": "ASES Cost Manager · AGPL-3.0-or-later · "
        "source: https://github.com/davesep77/ASES-Cost-Manager",
    },
)

# Let the app use the whole window: no page padding, no Streamlit header bar.
st.html(
    """<style>
    [data-testid="stMainBlockContainer"], .block-container {padding: 0 !important; max-width: 100% !important;}
    [data-testid="stHeader"] {display: none;}
    iframe {border: 0; display: block;}
    </style>"""
)

APP = Path(__file__).with_name("index.html")
HEIGHT = 940  # px; the app scrolls inside this frame


@st.cache_data(show_spinner=False)
def load_app(path: str, mtime: float) -> str:
    return Path(path).read_text(encoding="utf-8")


html = load_app(str(APP), APP.stat().st_mtime)

if hasattr(st, "iframe"):  # Streamlit 1.56+
    st.iframe(html, height=HEIGHT, alt="ASES Cost Manager")
else:  # older Streamlit (local testing)
    import streamlit.components.v1 as components

    components.html(html, height=HEIGHT, scrolling=True)
