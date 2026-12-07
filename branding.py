
import streamlit as st
from html import escape
import base64
from html import escape


def apply_branding():

    st.markdown("""
<style>

/* =========================================
   GLOBAL APPLICATION
   ========================================= */

.stApp {
    background-color: #F8F6F0;
    color: #234B38;
}

.block-container {
    max-width: 1450px;
    padding-top: 3rem;
    padding-bottom: 3rem;
    padding-left: 3rem;
    padding-right: 3rem;
}

/* Typography */

h1, h2, h3, h4 {
    color: #234B38 !important;
    font-weight: 700 !important;
    letter-spacing: -0.5px;
}

[data-testid="stMarkdownContainer"] p {
    line-height: 1.65;
}

[data-testid="stCaptionContainer"] p {
    color: #58665C !important;
    opacity: 1 !important;
}

/* =========================================
   SIDEBAR
   ========================================= */

[data-testid="stSidebar"] {
    background-color: #234B38;
    border-right: 1px solid #397052;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #F8F6F0 !important;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.18);
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 6px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 11px 12px;
    border-radius: 8px;
    cursor: pointer;
    transition: background-color 0.2s;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background-color: #397052;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background-color: #397052;
    border-left: 3px solid #E7D3AC;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #D4E5D8 !important;
}

[data-testid="stSidebar"] svg {
    color: #F8F6F0;
}

/* Sidebar branding */

.fairlane-brand {
    text-align: center;
    padding: 10px 8px 24px 8px;
}

.fairlane-brand-icon {
    font-size: 40px;
    margin-bottom: 12px;
}

.fairlane-brand-name {
    font-family: Georgia, serif;
    font-size: 27px;
    font-weight: 600;
    letter-spacing: 5px;
    color: #F8F6F0 !important;
}

.fairlane-brand-subtitle {
    font-size: 11px;
    letter-spacing: 4px;
    color: #E7D3AC !important;
    margin-top: 6px;
}

.fairlane-brand-line {
    width: 45px;
    height: 2px;
    background-color: #B18A52;
    margin: 18px auto;
}

.fairlane-brand-tagline {
    font-size: 12px;
    color: #D4E5D8 !important;
    line-height: 1.6;
}

/* =========================================
   HERO BANNER
   ========================================= */

.fairlane-hero {
    background: linear-gradient(
        120deg,
        #183B2B 0%,
        #234B38 55%,
        #397052 100%
    );
    padding: 48px 42px;
    border-radius: 20px;
    margin-bottom: 30px;
    border: 1px solid #397052;
}

.fairlane-hero .hero-eyebrow {
    color: #E7D3AC !important;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 18px;
}

.fairlane-hero .hero-title {
    font-family: Georgia, serif;
    font-size: clamp(30px, 4vw, 48px);
    font-weight: 400;
    color: #FFFFFF !important;
    line-height: 1.2;
    margin-bottom: 16px;
}

.fairlane-hero .hero-description {
    color: #E1EBE2 !important;
    font-size: 17px;
    line-height: 1.7;
    max-width: 650px;
}

/* =========================================
   CARDS AND CONTAINERS
   ========================================= */

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #DDE4DA;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(35,75,56,0.05);
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DDE4DA;
    border-radius: 14px;
    padding: 20px;
    box-shadow: 0 3px 12px rgba(35,75,56,0.05);
}

[data-testid="stMetricLabel"] p {
    color: #58665C !important;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #234B38 !important;
    font-weight: 700;
}

/* =========================================
   BUTTONS
   ========================================= */

.stButton button,
.stDownloadButton button,
.stFormSubmitButton button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 42px;
    transition: all 0.2s ease;
}

.stButton button[kind="primary"] {
    background-color: #234B38;
    border: 1px solid #234B38;
    color: #FFFFFF;
}

.stButton button[kind="primary"] p {
    color: #FFFFFF !important;
}

.stButton button[kind="secondary"] {
    background-color: #FFFFFF;
    border: 1px solid #397052;
    color: #234B38;
}

.stButton button[kind="secondary"]:hover {
    background-color: #EAEFE8;
    border-color: #234B38;
}

/* =========================================
   TABS
   ========================================= */

.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
}

.stTabs [data-baseweb="tab"] {
    color: #45594B;
    font-weight: 600;
    padding: 12px 8px;
}

.stTabs [aria-selected="true"] {
    color: #234B38 !important;
    font-weight: 700;
}

.stTabs [data-baseweb="tab-highlight"] {
    background-color: #397052;
}

/* =========================================
   WIDGETS AND CHARTS
   ========================================= */

[data-testid="stWidgetLabel"] p {
    font-weight: 600;
}

[data-testid="stPlotlyChart"] {
    border-radius: 12px;
}

hr {
    border-color: #D5DDD3;
}

@media (max-width: 768px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .fairlane-hero {
        padding: 28px 22px;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================
# SIDEBAR BRAND
# =========================================


def render_sidebar_brand():

    logo_svg = """
    <svg xmlns="http://www.w3.org/2000/svg"
         viewBox="0 0 120 110">

        <g stroke="#E7D3AC"
           stroke-width="2.5"
           fill="none"
           stroke-linecap="round"
           stroke-linejoin="round">

            <path d="M24 42 H85 V62
                     Q85 86 54.5 86
                     Q24 86 24 62 Z"/>

            <path d="M85 47 H94
                     C111 47 111 70 85 70"/>

            <path d="M54 42
                     C32 27 43 10 58 5
                     C73 21 72 32 54 42"/>

            <path d="M54 42 Q58 26 58 13"/>

            <path d="M15 95 H96"/>

        </g>

    </svg>
    """

    logo_encoded = base64.b64encode(
        logo_svg.encode("utf-8")
    ).decode("utf-8")

    html = (
        '<div class="fairlane-brand">'

        '<img '
        f'src="data:image/svg+xml;base64,{logo_encoded}" '
        'alt="Fairlane Coffee House Logo" '
        'style="width:105px; height:auto; '
        'display:block; margin:0 auto 22px auto;">'

        '<div class="fairlane-brand-name">'
        'FAIRLANE'
        '</div>'

        '<div class="fairlane-brand-subtitle">'
        'COFFEE HOUSE'
        '</div>'

        '<div class="fairlane-brand-line"></div>'

        '<div class="fairlane-brand-tagline">'
        'Coffee with purpose.<br>'
        'Wellness by design.'
        '</div>'

        '</div>'
    )

    st.markdown(
        html,
        unsafe_allow_html=True
    )



# =========================================
# REUSABLE HERO BANNER
# =========================================

def render_hero(eyebrow, title, description):

    html = (
        '<div class="fairlane-hero">'
        f'<div class="hero-eyebrow">{escape(eyebrow)}</div>'
        f'<div class="hero-title">{escape(title)}</div>'
        f'<div class="hero-description">'
        f'{escape(description)}'
        '</div>'
        '</div>'
    )

    st.markdown(
        html,
        unsafe_allow_html=True
    )
