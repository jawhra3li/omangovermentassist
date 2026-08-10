
import streamlit as st

from language import get_language


def apply_theme():

    language = get_language()

    if language == "ar":

        direction = "rtl"
        text_align = "right"

    else:

        direction = "ltr"
        text_align = "left"

    st.markdown(
        f"""
        <style>

        /* =================================================
           GLOBAL
        ================================================= */

        html, body, [class*="css"] {{

            font-family:
                "Tajawal",
                "Arial",
                sans-serif;
        }}


        .stApp {{

            background: #F5F7FA;

            color: #172B3A;
        }}


        /* =================================================
           RTL / LTR
        ================================================= */

        .main,
        .block-container {{

            direction: {direction};

            text-align: {text_align};
        }}


        /* =================================================
           MAIN CONTENT
        ================================================= */

        .block-container {{

            padding-top: 2rem;

            padding-bottom: 3rem;

            max-width: 1400px;
        }}


        /* =================================================
           SIDEBAR
        ================================================= */

        section[data-testid="stSidebar"] {{

            background: #172B3A;
        }}


        section[data-testid="stSidebar"] > div {{

            direction: {direction};

            text-align: {text_align};
        }}


        section[data-testid="stSidebar"] * {{

            color: #F4F7FA;
        }}


        section[data-testid="stSidebar"] hr {{

            border-color:
                rgba(255,255,255,0.14);
        }}


        /* =================================================
           HEADINGS
        ================================================= */

        h1, h2, h3, h4 {{

            color: #172B3A !important;

            font-family:
                "Tajawal",
                "Arial",
                sans-serif !important;
        }}


        /* =================================================
           SIDEBAR BUTTONS
        ================================================= */

        section[data-testid="stSidebar"]
        .stButton > button {{

            width: 100%;

            border-radius: 10px;

            border: 1px solid
                rgba(255,255,255,0.18);

            background:
                rgba(255,255,255,0.07);

            color: #FFFFFF !important;

            font-weight: 600;

            min-height: 42px;

            transition: all 0.2s ease;
        }}


        section[data-testid="stSidebar"]
        .stButton > button:hover {{

            background:
                rgba(255,255,255,0.14);

            border-color:
                rgba(255,255,255,0.35);

            color: #FFFFFF !important;
        }}


        /* =================================================
           SERVICE CARDS
        ================================================= */

        div[data-testid="stVerticalBlockBorderWrapper"] {{

            background: #FFFFFF;

            border: 1px solid #E3E8EF;

            border-radius: 16px;

            box-shadow:
                0 4px 14px
                rgba(23,43,58,0.05);

            transition:
                transform 0.2s ease,
                box-shadow 0.2s ease;
        }}


        div[data-testid="stVerticalBlockBorderWrapper"]:hover {{

            box-shadow:
                0 7px 20px
                rgba(23,43,58,0.09);
        }}


        /* =================================================
           BUTTONS
        ================================================= */

        .stButton > button {{

            border-radius: 10px;

            border: 1px solid #D7DEE7;

            background: #FFFFFF;

            color: #172B3A;

            font-weight: 600;

            min-height: 42px;

            transition: all 0.2s ease;
        }}


        .stButton > button:hover {{

            border-color: #2F6F95;

            color: #2F6F95;

            background: #F1F6FA;
        }}


        /* =================================================
           PRIMARY BUTTON
        ================================================= */

        .stButton > button[kind="primary"] {{

            background: #2F6F95;

            color: white;

            border: none;
        }}


        .stButton > button[kind="primary"]:hover {{

            background: #245B7A;

            color: white;
        }}


        /* =================================================
           CHAT
        ================================================= */

        div[data-testid="stChatInput"] {{

            border-radius: 14px;
        }}


        /* =================================================
           METRICS
        ================================================= */

        [data-testid="stMetricValue"] {{

            color: #172B3A;

            font-weight: 700;
        }}


        [data-testid="stMetricLabel"] {{

            color: #66788A;
        }}


        /* =================================================
           STATUS
        ================================================= */

        .status-active {{

            display: inline-flex;

            align-items: center;

            gap: 8px;

            padding: 7px 12px;

            border-radius: 20px;

            background: #EEF4F1;

            color: #356859;

            font-size: 0.85rem;

            font-weight: 600;
        }}


        .status-dot {{

            width: 8px;

            height: 8px;

            background: #4E9F75;

            border-radius: 50%;

            display: inline-block;
        }}


        /* =================================================
           LANGUAGE BUTTON
        ================================================= */

        .language-label {{

            font-size: 0.8rem;

            color: #AFC1D1 !important;

            margin-bottom: 5px;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )
