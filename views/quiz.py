"""Etapa 2 — Quiz de perfil: 5 perguntas que determinam o perfil do investidor."""

import streamlit as st

from data import QUESTIONS
from finance import calcular_perfil


def view_quiz() -> None:
    q_idx  = st.session_state.get("q_idx", 0)
    scores = st.session_state.get("scores", [])

    # Progresso
    progresso = q_idx / len(QUESTIONS)
    st.progress(progresso, text=f"Pergunta {q_idx + 1} de {len(QUESTIONS)}")
    st.markdown("<br>", unsafe_allow_html=True)

    q = QUESTIONS[q_idx]

    st.markdown(f"### {q['titulo']}")
    st.markdown("<br>", unsafe_allow_html=True)

    opcao_escolhida = st.radio(
        label="Escolha uma opção:",
        options=[o["texto"] for o in q["opcoes"]],
        index=None,
        key=f"radio_q{q_idx}",
        label_visibility="collapsed",
    )

    st.markdown("<br>", unsafe_allow_html=True)
    col_v, col_p = st.columns([1, 1])

    with col_v:
        if q_idx > 0:
            if st.button("Voltar"):
                st.session_state.q_idx  = q_idx - 1
                st.session_state.scores = scores[:-1]
                st.rerun()

    with col_p:
        if opcao_escolhida:
            if st.button("Avançar", type="primary"):
                score_escolhido = next(o["score"] for o in q["opcoes"] if o["texto"] == opcao_escolhida)
                novos_scores = scores + [score_escolhido]
                st.session_state.scores = novos_scores

                if q_idx + 1 >= len(QUESTIONS):
                    # Quiz completo -> calcular perfil
                    perfil = calcular_perfil(novos_scores)
                    st.session_state.perfil = perfil
                    st.session_state.etapa  = "perfil"
                else:
                    st.session_state.q_idx = q_idx + 1
                st.rerun()
        else:
            st.button("Avançar", type="primary", disabled=True)


