"""
utils.py

Shared helpers for the UI layer only. No backend / agent logic lives here.
"""

import os
import base64
import functools
import streamlit as st

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")


# ==========================================================
# Session State
# ==========================================================

def init_session_state():
    defaults = {
        "messages": [],            # list[{"role","content","result"?}]
        "pending_question": None,  # question queued by a quick-question card
        "retry_question": None,    # question queued by an error's "retry" button
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def queue_question(question: str):
    """Called by quick-question card buttons."""
    st.session_state.pending_question = question


def pop_pending_question():
    question = st.session_state.get("pending_question")
    st.session_state.pending_question = None
    return question


def queue_retry(question: str):
    """Called by the 'إعادة المحاولة' button on a failed answer."""
    st.session_state.retry_question = question


def pop_retry_question():
    question = st.session_state.get("retry_question")
    st.session_state.retry_question = None
    return question


def clear_conversation():
    st.session_state.messages = []


# ==========================================================
# Confidence — three compact tiers (high / medium / low), each
# with its own color + label, matching the product brief.
# ==========================================================

def confidence_meta(confidence):
    """Returns (color, dot_icon, label) for a given confidence percentage."""
    try:
        confidence = float(confidence)
    except (TypeError, ValueError):
        confidence = 0

    if confidence >= 85:
        return "#16A34A", "🟢", "ثقة عالية"
    if confidence >= 60:
        return "#F59E0B", "🟡", "ثقة متوسطة"
    return "#DC2626", "🔴", "ثقة منخفضة"


# ==========================================================
# Safe Access Helpers
# ==========================================================

def safe_get(d, key, default=None):
    if isinstance(d, dict):
        return d.get(key, default)
    return default


# ==========================================================
# Action label mapping (presentational only — one elegant label
# per action type, matching the exact wording requested)
# ==========================================================

ACTION_LABELS = {
    "OPEN_URL": "فتح الخدمة الإلكترونية",
    "OPEN_LINK": "فتح الخدمة الإلكترونية",
    "SERVICE": "فتح الخدمة الإلكترونية",
    "START_SERVICE": "بدء الخدمة",
    "DOWNLOAD": "تحميل النموذج",
    "DOWNLOAD_FORM": "تحميل النموذج",
    "BOOK_APPOINTMENT": "حجز موعد",
    "APPOINTMENT": "حجز موعد",
    "NONE": None,
}


def action_label(action_type: str) -> str:
    if not action_type:
        return "فتح الخدمة الإلكترونية"
    key = str(action_type).strip().upper()
    return ACTION_LABELS.get(key) or "فتح الخدمة الإلكترونية"


def find_url(*dicts):
    """Look for a plausible URL across several dicts / key names."""
    url_keys = ("url", "link", "form_url", "target_url", "href", "download_url")
    for d in dicts:
        if isinstance(d, dict):
            for k in url_keys:
                v = d.get(k)
                if isinstance(v, str) and v.strip().lower().startswith("http"):
                    return v
    return None


# ==========================================================
# Asset Loading (Oman flag / emblem only, used in the hero)
# ==========================================================

@functools.lru_cache(maxsize=None)
def get_asset_base64(filename: str) -> str:
    """
    Reads a file from ./assets and returns its base64 string so it can be
    embedded directly in HTML (data URI). Returns "" if missing so the UI
    degrades gracefully instead of crashing.
    """
    path = os.path.join(ASSETS_DIR, filename)
    try:
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")
    except FileNotFoundError:
        return ""


def asset_data_uri(filename: str, mime: str = "image/png") -> str:
    b64 = get_asset_base64(filename)
    if not b64:
        return ""
    return f"data:{mime};base64,{b64}"
