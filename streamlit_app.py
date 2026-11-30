# SPDX-License-Identifier: AGPL-3.0-or-later
"""Streamlit host for ASES Cost Manager.

The whole app is the self-contained page index.html. Sending its 1.3 MB through
Streamlit's live connection is slow and can fail, so it is sent gzip-compressed
(about 280 KB) and unpacked in the visitor's browser.
"""
import base64
import gzip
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

# Fill the window: no page padding or Streamlit header; the app frame is as tall as the screen.
st.html(
    """<style>
    [data-testid="stMainBlockContainer"], .block-container {padding: 0 !important; max-width: 100% !important;}
    [data-testid="stHeader"], [data-testid="stToolbar"], footer {display: none !important;}
    [data-testid="stVerticalBlock"] {gap: 0 !important;}
    iframe {border: 0 !important; display: block; width: 100% !important; height: 100vh !important;}
    </style>"""
)

APP = Path(__file__).with_name("index.html")

LOADER = """<!doctype html><html><head><meta charset="utf-8">
<style>html,body{margin:0;height:100%;background:#0f2440;color:#cfe0f5;font:15px system-ui,sans-serif}
#l{display:flex;height:100%;align-items:center;justify-content:center;gap:12px}
#l i{width:18px;height:18px;border:3px solid #cfe0f5;border-top-color:#ffc35a;border-radius:50%;animation:s 1s linear infinite}
@keyframes s{to{transform:rotate(360deg)}}</style></head>
<body><div id="l"><i></i>Loading ASES Cost Manager…</div>
<script>
(async () => {
  const b64 = "__DATA__";
  try {
    const bytes = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
    const html = await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"))).text();
    document.open(); document.write(html); document.close();
  } catch (e) {
    document.getElementById("l").textContent = "This browser could not open the app (" + e.message + "). Please use a current Chrome, Edge, Firefox or Safari.";
  }
})();
</script></body></html>"""


@st.cache_data(show_spinner=False)
def packed_app(path: str, mtime: float) -> str:
    data = base64.b64encode(gzip.compress(Path(path).read_bytes(), 9)).decode("ascii")
    return LOADER.replace("__DATA__", data)


html = packed_app(str(APP), APP.stat().st_mtime)

if hasattr(st, "iframe"):  # Streamlit 1.56+
    st.iframe(html, height=900, alt="ASES Cost Manager")
else:
    import streamlit.components.v1 as components

    components.html(html, height=900, scrolling=True)
