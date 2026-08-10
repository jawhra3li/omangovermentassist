import streamlit as st

from language import init_language
from theme import apply_theme

from ui.sidebar import render_sidebar
from ui.chat import render_chat


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Oman Government AI",
    page_icon="🇴🇲",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# LANGUAGE
# =========================================================

init_language()


# =========================================================
# THEME
# =========================================================

apply_theme()


# =========================================================
# SIDEBAR
# =========================================================

render_sidebar()


# =========================================================
# CHAT / DASHBOARD
# =========================================================

render_chat()