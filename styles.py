"""
styles.py

Premium, minimal SaaS look for a government AI product — a
ChatGPT/Claude-style assistant with an Omani identity.

Palette (per the product brief):
    PRIMARY    #0F172A  deep navy      — sidebar, dark text, user bubble
    SECONDARY  #2563EB  Omani sky blue — primary actions, links, focus
    ACCENT     #3B82F6  lighter blue   — hover states, subtle accents
    BG         #F8FAFC  page background
    BORDER     #E5E7EB  hairlines / card borders
    SUCCESS    #16A34A  high confidence only
    WARNING    #F59E0B  medium confidence only
    DANGER     #DC2626  low confidence / errors only
Green is reserved for success states — it is not used decoratively
anywhere else in the interface.
"""

import streamlit as st

BG = "#F8FAFC"
PRIMARY = "#0F172A"
PRIMARY_SOFT = "#1E293B"
SECONDARY = "#2563EB"
ACCENT = "#3B82F6"
BORDER = "#E5E7EB"
WHITE = "#FFFFFF"
SUCCESS = "#16A34A"
WARNING = "#F59E0B"
DANGER = "#DC2626"

# A very quiet Islamic-lattice motif, drawn purely in CSS (two crossing
# hairline grids) rather than a photographic pattern — this is the
# signature background texture, used at ~3% opacity everywhere and a
# touch stronger only inside the hero.
LATTICE = (
    f"repeating-linear-gradient(45deg, rgba(15,23,42,0.05) 0, rgba(15,23,42,0.05) 1px, "
    f"transparent 1px, transparent 42px),"
    f"repeating-linear-gradient(-45deg, rgba(15,23,42,0.05) 0, rgba(15,23,42,0.05) 1px, "
    f"transparent 1px, transparent 42px)"
)


def inject_css():
    st.markdown(
        f"""
<style>

/* ==========================================================
   Fonts & Base
========================================================== */

@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&family=Tajawal:wght@400;500;700&display=swap');

html, body, [class*="css"] {{
    font-family: 'Cairo', 'Tajawal', -apple-system, BlinkMacSystemFont, sans-serif;
    background: {BG};
}}

[data-testid="stAppViewContainer"] {{
    background-color: {BG};
    background-image: {LATTICE};
}}

.block-container {{
    padding-top: 0.6rem;
    padding-bottom: 0.75rem;
    max-width: 1080px;
    direction: rtl;
    text-align: right;
}}

[data-testid="stHorizontalBlock"] {{ direction: ltr !important; gap: 0.6rem !important; }}
[data-testid="stHorizontalBlock"] > div {{ direction: rtl; text-align: right; }}
[data-testid="stSidebar"] {{ direction: rtl; text-align: right; }}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {{ gap: 0.35rem !important; }}

#MainMenu, footer, header {{ visibility: hidden; }}

.auto-dir {{ direction: rtl; unicode-bidi: plaintext; text-align: right; }}

/* ==========================================================
   Animations
========================================================== */

@keyframes fadeInUp {{
    from {{ opacity: 0; transform: translateY(8px); }}
    to   {{ opacity: 1; transform: translateY(0); }}
}}
@keyframes fadeIn {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
@keyframes typingDot {{
    0%, 60%, 100% {{ transform: translateY(0); opacity: .4; }}
    30% {{ transform: translateY(-4px); opacity: 1; }}
}}

.fade-in-up {{ animation: fadeInUp .3s ease both; }}
.fade-in {{ animation: fadeIn .35s ease both; }}

@media (prefers-reduced-motion: reduce) {{
    *, *::before, *::after {{ animation-duration: 0.001ms !important; animation-iteration-count: 1 !important; }}
}}

html {{ scroll-behavior: smooth; }}

/* ==========================================================
   Hero — compact premium card with a quiet skyline silhouette
   and small, non-technical status badges.
========================================================== */

.hero {{
    position: relative;
    overflow: hidden;
    background: linear-gradient(120deg, {PRIMARY} 0%, {PRIMARY_SOFT} 55%, {SECONDARY} 140%);
    border-radius: 18px;
    padding: 18px 24px 16px 24px;
    color: white;
    margin-bottom: 10px;
    box-shadow: 0 10px 26px -14px rgba(15,23,42,.45);
    animation: fadeInUp .35s ease both;
}}

/* quiet skyline silhouette — domes / minaret / fort battlements,
   a stylized Omani identity mark rather than a literal map */
.hero::before {{
    content: "";
    position: absolute;
    inset: 0;
    background-image: {LATTICE};
    opacity: .5;
    pointer-events: none;
}}
.hero::after {{
    content: "";
    position: absolute;
    left: 0; right: 0; bottom: -6px;
    height: 46px;
    opacity: .16;
    pointer-events: none;
    background-repeat: repeat-x;
    background-size: 220px 46px;
    background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='46' viewBox='0 0 220 46'><path d='M0 46 L0 30 L14 30 L14 20 L22 20 L22 30 L36 30 L36 12 Q44 2 52 12 L52 30 L70 30 L70 24 L78 24 L78 30 L96 30 L96 8 Q104 -2 112 8 L112 30 L130 30 L130 22 L138 22 L138 30 L156 30 L156 16 Q164 6 172 16 L172 30 L190 30 L190 26 L198 26 L198 30 L220 30 L220 46 Z' fill='white'/></svg>");
}}

.hero-row {{
    position: relative;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    flex-wrap: wrap;
}}

.hero-text h1 {{ margin: 0; font-size: 22px; font-weight: 800; }}
.hero-text p {{ margin-top: 4px; font-size: 12.5px; opacity: .85; max-width: 480px; }}

.hero-emblem-cluster {{
    position: relative;
    display: flex;
    align-items: center;
    gap: 10px;
    background: rgba(255,255,255,.08);
    border: 1px solid rgba(255,255,255,.18);
    padding: 6px 14px;
    border-radius: 12px;
    flex-shrink: 0;
}}
.hero-emblem-cluster img {{ height: 28px; width: auto; object-fit: contain; }}
.hero-flag-badge {{ width: 32px; height: 22px; border-radius: 4px; overflow: hidden; }}
.hero-flag-badge img {{ width: 100%; height: 100%; object-fit: cover; }}

.hero-badges {{
    position: relative;
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-top: 12px;
}}
.status-badge {{
    font-size: 11px;
    font-weight: 700;
    background: rgba(255,255,255,.10);
    border: 1px solid rgba(255,255,255,.16);
    padding: 3px 10px;
    border-radius: 999px;
    white-space: nowrap;
}}

/* ==========================================================
   Chat — built on Streamlit's real chat message DOM.
   No separate cards, no boxed "sections" — just compact bubbles
   so the conversation reads as one continuous thread.
========================================================== */

[data-testid="stChatMessage"] {{
    background: transparent;
    box-shadow: none;
    border: none;
    padding: 2px 0;
    margin-bottom: 0;
    display: flex;
    align-items: flex-start;
    gap: 8px;
    animation: fadeInUp .25s ease both;
}}

[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {{
    flex-direction: row-reverse;
}}

[data-testid="stChatMessageAvatarUser"],
[data-testid="stChatMessageAvatarAssistant"] {{
    width: 28px !important;
    height: 28px !important;
    border-radius: 50% !important;
    display: flex !important;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    flex-shrink: 0;
    margin-top: 2px;
}}
[data-testid="stChatMessageAvatarUser"] {{ background: {SECONDARY} !important; color: white; }}
[data-testid="stChatMessageAvatarAssistant"] {{ background: {PRIMARY} !important; color: white; }}

[data-testid="stChatMessageContent"] {{
    position: relative;
    padding: 9px 13px;
    border-radius: 14px;
    font-size: 14.5px;
    line-height: 1.7;
    max-width: 78%;
    background: {WHITE};
    color: {PRIMARY};
    border: 1px solid {BORDER};
    border-top-right-radius: 3px;
}}

[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] {{
    background: {SECONDARY};
    color: white;
    border: none;
    border-top-left-radius: 3px;
    border-top-right-radius: 14px;
    margin-right: auto;
}}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] * {{
    color: white !important;
}}

[data-testid="stChatMessageContent"] p {{ margin-bottom: 5px; }}
[data-testid="stChatMessageContent"] p:last-child {{ margin-bottom: 0; }}

/* Typing indicator — bouncing dots + a short status label */
.typing-wrap {{
    display: flex; align-items: center; gap: 8px;
    padding: 9px 13px;
    background: {WHITE};
    border: 1px solid {BORDER};
    border-radius: 14px;
    width: fit-content;
}}
.typing-dot {{
    width: 6px; height: 6px; border-radius: 50%;
    background: {SECONDARY};
    animation: typingDot 1.1s infinite ease-in-out;
}}
.typing-dot:nth-child(2) {{ animation-delay: .15s; }}
.typing-dot:nth-child(3) {{ animation-delay: .3s; background: {ACCENT}; }}
.typing-label {{ font-size: 12.5px; color: #64748B; font-weight: 600; }}

/* ==========================================================
   Confidence pill — a single compact inline line under the
   answer. No card, no chart, minimal height.
========================================================== */

.confidence-badge {{
    display: inline-block;
    background: {BG};
    border: 1px solid {BORDER};
    border-radius: 999px;
    padding: 2px 10px;
    font-size: 11px;
    font-weight: 800;
    white-space: nowrap;
}}

/* ==========================================================
   Sources accordion — native expander, compact document cards.
========================================================== */

[data-testid="stExpander"] {{
    border: none !important;
    box-shadow: none !important;
    background: transparent !important;
    margin: 4px 0 0 0 !important;
}}
[data-testid="stExpander"] summary {{
    font-size: 12.5px !important;
    font-weight: 700;
    color: #64748B !important;
    padding: 2px 0 !important;
    min-height: 0 !important;
}}
[data-testid="stExpander"] details {{
    border: none !important;
}}
.source-item {{
    display: flex;
    gap: 8px;
    align-items: flex-start;
    background: {BG};
    border: 1px solid {BORDER};
    border-radius: 10px;
    padding: 8px 10px;
    margin-bottom: 6px;
    font-size: 12.5px;
    transition: box-shadow .15s ease, transform .15s ease;
}}
.source-item:hover {{ box-shadow: 0 4px 12px rgba(15,23,42,.06); transform: translateY(-1px); }}
.source-icon {{ font-size: 15px; line-height: 1.4; }}
.source-text {{ display: flex; flex-direction: column; gap: 1px; }}
.source-file {{ font-weight: 700; color: {PRIMARY}; }}
.source-page {{ font-size: 11.5px; color: #64748B; }}

/* ==========================================================
   Error alert — friendly, calm, with a retry action.
========================================================== */

.error-alert {{
    display: flex;
    align-items: flex-start;
    gap: 8px;
    background: #FEF2F2;
    border: 1px solid #FECACA;
    border-radius: 12px;
    padding: 10px 12px;
    margin: 4px 0 8px 0;
    font-size: 13px;
    color: #7F1D1D;
    animation: fadeIn .25s ease both;
}}
.error-alert-icon {{ font-size: 15px; }}
[class*="st-key-retry_"] button, [class*="st-key-retry_"] .stButton > button {{
    background: {WHITE} !important;
    color: {DANGER} !important;
    border: 1px solid #FECACA !important;
    font-size: 12.5px !important;
    height: 34px !important;
    padding: 0 14px !important;
    box-shadow: none !important;
}}
[class*="st-key-retry_"] button:hover {{ background: #FEF2F2 !important; }}

/* Action button uses the general .stButton / .stLinkButton styling
   below — deliberately no custom wrapper <div> around it, since a
   manually opened/closed tag around a Streamlit widget across two
   separate st.markdown() calls does not produce valid nested HTML. */

/* ==========================================================
   Sidebar — simplified, no technical panels
========================================================== */

[data-testid="stSidebar"] {{
    background: {PRIMARY};
}}
[data-testid="stSidebar"] * {{ color: #E2E8F0 !important; }}

.sidebar-brand-row {{ display:flex; align-items:center; gap:9px; margin-bottom:2px; }}
.sidebar-logo {{
    width: 32px; height: 32px; border-radius: 9px;
    background: {SECONDARY};
    display:flex; align-items:center; justify-content:center;
    font-size: 15px;
}}
.sidebar-brand {{ font-size: 15px; font-weight: 800; color: white !important; }}
.sidebar-sub {{ font-size: 11px; color: #94A3B8 !important; margin-bottom: 10px; }}

.section-title {{
    font-size: 11.5px;
    font-weight: 800;
    color: #94A3B8 !important;
    margin: 8px 0 4px 0;
}}

/* Quick-service cards — each is a real bordered panel: the
   st.container(key="svc_card_i") wrapper gets class st-key-svc_card_i
   from Streamlit, so the icon/title/description AND the button below
   it all sit inside one visual box, not two floating pieces. */
[class*="st-key-svc_card_"] {{
    background: rgba(255,255,255,.04);
    border: 1px solid rgba(255,255,255,.10);
    border-radius: 12px;
    padding: 10px 12px 10px 12px;
    margin-bottom: 8px;
    box-shadow: 0 2px 8px rgba(0,0,0,.12);
    transition: background .15s ease, transform .15s ease, box-shadow .15s ease;
}}
[class*="st-key-svc_card_"]:hover {{
    background: rgba(255,255,255,.07);
    transform: translateY(-1px);
    box-shadow: 0 6px 16px rgba(0,0,0,.18);
}}
.service-icon {{ font-size: 16px; }}
.service-title {{ font-size: 12.5px; font-weight: 800; color: white !important; margin-top: 2px; }}
.service-desc {{ font-size: 10.5px; color: #94A3B8 !important; margin: 1px 0 8px 0; }}

[class*="st-key-svc_q_"] button {{
    background: transparent !important;
    border: 1px solid rgba(37,99,235,.55) !important;
    color: #93C5FD !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    font-size: 11.5px !important;
    height: 30px !important;
    box-shadow: none !important;
}}
[class*="st-key-svc_q_"] button:hover {{ background: rgba(37,99,235,.15) !important; }}

/* Stat tiles — إحصائيات اليوم: three tiny bordered panels showing
   only harmless usage counts (never model/route/backend details). */
[class*="st-key-stat_card_"] {{
    background: rgba(255,255,255,.04);
    border: 1px solid rgba(255,255,255,.10);
    border-radius: 12px;
    padding: 8px 4px 9px 4px;
    text-align: center;
}}
.stat-icon {{ font-size: 14px; }}
.stat-value {{ font-size: 15px; font-weight: 800; color: white !important; line-height: 1.3; }}
.stat-label {{ font-size: 9.5px; color: #94A3B8 !important; }}

[class*="st-key-faq_q_"] button {{
    background: rgba(255,255,255,.04) !important;
    border: 1px solid rgba(255,255,255,.09) !important;
    border-radius: 10px !important;
    text-align: right !important;
    justify-content: flex-start !important;
    font-weight: 600 !important;
    font-size: 12px !important;
    height: auto !important;
    padding: 8px 10px !important;
    white-space: normal !important;
    box-shadow: none !important;
    margin-bottom: 2px !important;
}}
[class*="st-key-faq_q_"] button:hover {{ background: rgba(255,255,255,.09) !important; }}

[class*="st-key-clear_chat_btn"] button {{
    background: rgba(220,38,38,.15) !important;
    border: 1px solid rgba(220,38,38,.4) !important;
    color: #FCA5A5 !important;
    box-shadow: none !important;
}}
[class*="st-key-clear_chat_btn"] button:hover {{ background: rgba(220,38,38,.26) !important; }}

/* ==========================================================
   Welcome screen — minimal, quick-question cards
========================================================== */

.welcome-wrap {{
    text-align: center;
    padding: 16px 10px 6px 10px;
    animation: fadeInUp .35s ease both;
}}
.welcome-icon {{ font-size: 28px; margin-bottom: 4px; }}
.welcome-title {{ font-size: 18px; font-weight: 800; color: {PRIMARY}; margin-bottom: 3px; }}
.welcome-sub {{ font-size: 13px; color: #64748B; max-width: 460px; margin: 0 auto 12px auto; }}

[class*="st-key-welcome_q_"] button {{
    background: {WHITE} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 14px !important;
    color: {PRIMARY} !important;
    font-weight: 700 !important;
    font-size: 13px !important;
    text-align: right !important;
    justify-content: flex-start !important;
    height: auto !important;
    padding: 10px 14px !important;
    white-space: normal !important;
    box-shadow: 0 3px 10px rgba(15,23,42,.05) !important;
    transition: transform .15s ease, box-shadow .15s ease !important;
}}
[class*="st-key-welcome_q_"] button:hover {{
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 18px rgba(37,99,235,.14) !important;
    border-color: {SECONDARY} !important;
}}

/* ==========================================================
   Buttons (general)
========================================================== */

.stButton > button {{
    background: {SECONDARY};
    color: white;
    border: none;
    border-radius: 12px;
    height: 40px;
    font-weight: 700;
    font-size: 13.5px;
    font-family: 'Cairo', 'Tajawal', sans-serif;
    transition: filter .15s ease, transform .1s ease;
}}
.stButton > button:hover {{ filter: brightness(1.1); }}
.stButton > button:active {{ transform: scale(.98); }}

.stLinkButton a {{
    background: {SECONDARY} !important;
    color: white !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    border: none !important;
}}

/* ==========================================================
   Chat input — fixed at the bottom by Streamlit natively
========================================================== */

[data-testid="stChatInput"] {{ direction: rtl; }}
[data-testid="stChatInput"] textarea {{
    border-radius: 14px !important;
    text-align: right !important;
    font-family: 'Cairo', 'Tajawal', sans-serif !important;
}}
[data-testid="stChatInput"] button {{ background: {SECONDARY} !important; }}

.input-footnote {{
    text-align: center;
    font-size: 10.5px;
    color: #94A3B8;
    margin-top: 4px;
}}

/* ==========================================================
   Scrollbar
========================================================== */

::-webkit-scrollbar {{ width: 7px; height: 7px; }}
::-webkit-scrollbar-thumb {{ background: {SECONDARY}; border-radius: 10px; }}
::-webkit-scrollbar-track {{ background: {BORDER}; }}

hr {{ border-color: {BORDER} !important; }}

/* Keyboard focus visibility */
button:focus-visible, textarea:focus-visible, a:focus-visible {{
    outline: 2px solid {ACCENT} !important;
    outline-offset: 2px !important;
}}

/* ==========================================================
   Mobile responsiveness
========================================================== */

@media (max-width: 640px) {{
    .block-container {{ padding-left: 0.6rem; padding-right: 0.6rem; }}
    .hero {{ padding: 14px 16px 12px 16px; border-radius: 14px; }}
    .hero-text h1 {{ font-size: 18px; }}
    .hero-text p {{ font-size: 11.5px; }}
    .hero-emblem-cluster img {{ height: 22px; }}
    .status-badge {{ font-size: 10px; padding: 2px 8px; }}
    [data-testid="stChatMessageContent"] {{ max-width: 88%; font-size: 14px; }}
    [class*="st-key-svc_card_"] {{ padding: 8px 10px 8px 10px; }}
}}

</style>
        """,
        unsafe_allow_html=True,
    )
