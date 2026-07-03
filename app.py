# =============================================================================
#  SIMULADOR DE CARTEIRA DE INVESTIMENTOS  —  Ferramenta Educacional
#  Execute com:  streamlit run app.py
#
#  Este arquivo é apenas o ponto de entrada: configura a página, injeta o
#  CSS, inicializa o estado da sessão, renderiza a sidebar e roteia para a
#  view (etapa) correspondente. Toda a lógica de dados, cálculo, gráficos
#  e interface de cada etapa vive nos demais módulos do projeto.
# =============================================================================

import streamlit as st

from styles import inject_css
from sidebar import render_sidebar

from views.inicio import view_inicio
from views.quiz import view_quiz
from views.perfil import view_perfil
from views.ativos import view_ativos
from views.alocacao import view_alocacao
from views.projecao import view_projecao

st.set_page_config(
    page_title="Simulador de Carteira",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()

# ─────────────────────────────────────────────────────────────────────────────
#  ESTADO DA SESSÃO
# ─────────────────────────────────────────────────────────────────────────────

if "etapa" not in st.session_state:
    st.session_state.etapa = "inicio"
# etapas: inicio -> quiz -> perfil -> ativos -> alocacao -> projecao

render_sidebar()

# ─────────────────────────────────────────────────────────────────────────────
#  ROTEAMENTO ENTRE ETAPAS
# ─────────────────────────────────────────────────────────────────────────────

VIEWS = {
    "inicio": view_inicio,
    "quiz": view_quiz,
    "perfil": view_perfil,
    "ativos": view_ativos,
    "alocacao": view_alocacao,
    "projecao": view_projecao,
}

VIEWS[st.session_state.etapa]()
