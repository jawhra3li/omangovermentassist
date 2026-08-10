"""
components.py

Small, reusable presentational building blocks.

Chat bubbles are built on Streamlit's native chat message DOM
(stChatMessage / stChatMessageContent) — see styles.py — so nothing is
manually nested via split <div> tags, and every HTML string here is a
single line with no leading blank line (the combination that previously
made Streamlit's markdown parser render HTML as literal text).
"""

import html
import streamlit as st

from utils import asset_data_uri

STATUS_BADGES = (
    ("🟢", "متصل"),
    ("🔒", "آمن"),
    ("⚡", "سريع"),
    ("🏛", "المصادر الرسمية"),
)


# ==========================================================
# Hero Header — compact premium card: emblem/flag, title,
# subtitle, and small non-technical status badges only.
# ==========================================================

def hero_header():
    flag_uri = asset_data_uri("flag.png")
    emblem_uri = asset_data_uri("emblem.png")

    flag_html = f'<div class="hero-flag-badge"><img src="{flag_uri}" alt="علم عمان"/></div>' if flag_uri else ""
    emblem_html = f'<img src="{emblem_uri}" alt="شعار عمان"/>' if emblem_uri else ""

    # If neither asset loaded (e.g. the assets/ folder wasn't placed next
    # to app.py), skip the cluster entirely rather than showing an empty
    # decorative box with nothing inside it.
    cluster_html = (
        f'<div class="hero-emblem-cluster">{flag_html}{emblem_html}</div>'
        if (flag_html or emblem_html) else ""
    )

    badges_html = "".join(
        f'<span class="status-badge">{icon} {label}</span>' for icon, label in STATUS_BADGES
    )

    hero_html = (
        '<div class="hero">'
        '<div class="hero-row">'
        '<div class="hero-text">'
        '<h1>المساعد الحكومي الذكي</h1>'
        '<p>مساعد ذكي للإجابة عن الخدمات والإجراءات الحكومية في سلطنة عمان اعتماداً على المصادر الرسمية.</p>'
        '</div>'
        f'{cluster_html}'
        '</div>'
        f'<div class="hero-badges">{badges_html}</div>'
        '</div>'
    )
    st.markdown(hero_html, unsafe_allow_html=True)


# ==========================================================
# Chat Bubbles — no "You"/"Assistant" labels, by design: the
# avatar + bubble color already tell them apart, matching how
# ChatGPT itself keeps each turn unlabeled and quiet.
# ==========================================================

def user_bubble(text: str):
    """Call once inside `with st.chat_message("user", avatar="👤"):`."""
    safe = html.escape(text)
    st.markdown(f'<div class="auto-dir">{safe}</div>', unsafe_allow_html=True)


def typing_indicator(placeholder):
    placeholder.markdown(
        '<div class="typing-wrap">'
        '<div class="typing-dot"></div><div class="typing-dot"></div><div class="typing-dot"></div>'
        '<span class="typing-label">جاري البحث في المصادر الرسمية…</span>'
        '</div>',
        unsafe_allow_html=True,
    )


def section_title(text: str):
    st.markdown(f'<div class="section-title">{text}</div>', unsafe_allow_html=True)
