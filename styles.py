"""CSS global da aplicação (cores, cards, sidebar, expanders etc.)."""

import streamlit as st


def inject_css() -> None:
    """Injeta o CSS global da aplicação. Deve ser chamado uma vez, logo após
    `st.set_page_config`, antes de renderizar qualquer conteúdo."""
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif;
    background: #FFFFFF !important;
    color: #111827 !important;
}

#MainMenu, footer { visibility: hidden; }

/* ── Base ── */
h1, h2, h3, h4, h5, h6, p, span, div, label {
    color: #111827;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: #FFFFFF !important;
    border-right: 1px solid #E5E7EB;
}
section[data-testid="stSidebar"] * {
    color: #111827 !important;
}
section[data-testid="stSidebar"] .stMarkdown p,
section[data-testid="stSidebar"] .stMarkdown span,
section[data-testid="stSidebar"] .stMarkdown h3 {
    color: #111827 !important;
}
section[data-testid="stSidebar"] hr {
    border-color: #E5E7EB;
}
section[data-testid="stSidebar"] button,
div[data-testid="stButton"] button {
    background: #FFFFFF !important;
    color: #111827 !important;
    border: 1px solid #D1D5DB !important;
    border-radius: 8px;
    font-weight: 500;
}
section[data-testid="stSidebar"] button:hover,
div[data-testid="stButton"] button:hover {
    background: #F9FAFB !important;
    color: #111827 !important;
    border-color: #9CA3AF !important;
}
section[data-testid="stSidebar"] button:disabled {
    background: #F3F4F6 !important;
    color: #9CA3AF !important;
    border-color: #E5E7EB !important;
}
button[kind="primary"],
div[data-testid="stButton"] button[kind="primary"] {
    background: #111827 !important;
    color: #FFFFFF !important;
    border: 1px solid #111827 !important;
}
button[kind="primary"] *,
div[data-testid="stButton"] button[kind="primary"] * {
    color: #FFFFFF !important;
}
section[data-testid="stSidebar"] button[kind="secondary"][disabled] {
    background: #FFFFFF !important;
    color: #111827 !important;
    border: 1px solid #111827 !important;
    opacity: 1 !important;
}

/* ── Cards and text ── */
.titulo-principal { font-size: 26px; font-weight: 600; color: #111827; }
.subtitulo       { font-size: 14px; color: #4B5563; margin-bottom: 24px; }

.card {
    background: #FFFFFF; border: 1px solid #E5E7EB;
    border-radius: 12px; padding: 20px 24px; margin-bottom: 14px;
    color: #111827;
}
.card h4, .card p, .card div { color: #111827 !important; }

.card-cinza {
    background: #F9FAFB; border: 1px solid #E5E7EB;
    border-radius: 10px; padding: 14px 18px; margin-bottom: 10px;
    color: #111827;
}
.card-cinza div, .card-cinza span, .card-cinza b { color: #111827 !important; }

.metric-box {
    background: #FFFFFF; border-radius: 10px;
    padding: 16px; text-align: center;
    border: 1px solid #E5E7EB;
}
.metric-label { font-size: 11px; color: #4B5563 !important; text-transform: uppercase; letter-spacing:.06em; }
.metric-val   { font-size: 22px; font-weight: 600; color: #111827 !important; }

.tag {
    display: inline-block; padding: 3px 10px;
    border-radius: 999px; font-size: 11px; font-weight: 600;
    color: #111827 !important; background: #F3F4F6 !important;
}
.disclaimer {
    font-size: 12px; color: #374151;
    background: #F9FAFB; border-left: 3px solid #D1D5DB;
    padding: 10px 14px; border-radius: 4px; margin-top: 16px;
}

/* ── Streamlit components ── */
.stTabs [data-baseweb="tab"] { color: #4B5563 !important; }
.stTabs [aria-selected="true"] { color: #111827 !important; }
.stAlert, [data-testid="stAlert"] {
    background: #F9FAFB !important;
    color: #111827 !important;
    border: 1px solid #E5E7EB !important;
}
.stAlert *, [data-testid="stAlert"] * { color: #111827 !important; }
[data-testid="stMetricValue"], [data-testid="stMetricLabel"] { color: #111827 !important; }

/* ── Expanders (fix: dark bar covering text after click) ── */
[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 10px !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] details summary {
    background: #FFFFFF !important;
    color: #111827 !important;
}
[data-testid="stExpander"] summary:hover,
[data-testid="stExpander"] summary:focus,
[data-testid="stExpander"] summary:active,
[data-testid="stExpander"] summary[aria-expanded="true"],
[data-testid="stExpander"] details[open] summary {
    background: #FFFFFF !important;
    color: #111827 !important;
    outline: none !important;
    box-shadow: none !important;
}
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span,
[data-testid="stExpander"] summary div {
    color: #111827 !important;
    background: transparent !important;
}
[data-testid="stExpander"] summary svg {
    fill: #111827 !important;
}
</style>
""", unsafe_allow_html=True)
