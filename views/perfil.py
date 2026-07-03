"""Etapa 3 — Resultado do perfil: descrição, alocação típica e respostas."""

import streamlit as st

from data import PERFIS, QUESTIONS


def view_perfil() -> None:
    perfil_nome = st.session_state.perfil
    p = PERFIS[perfil_nome]
    scores = st.session_state.get("scores", [])

    st.markdown("## Seu Perfil de Investidor")
    st.markdown("<br>", unsafe_allow_html=True)

    col_p, col_d = st.columns([1, 2], gap="large")

    with col_p:
        st.markdown(f"""
        <div style="background:#FFFFFF;border:2px solid #111827;border-radius:16px;
                    padding:30px;text-align:center;">
          <div style="font-size:26px;font-weight:700;color:#111827;">{perfil_nome}</div>
          <div style="font-size:13px;color:#374151;margin-top:8px;">
            Pontuação: {sum(scores)} de 20
          </div>
        </div>
        """, unsafe_allow_html=True)

    with col_d:
        st.markdown(f"""
        <div class="card">
          <h4 style="margin-top:0;color:#111827;">Sobre o perfil {perfil_nome}</h4>
          <p style="color:#374151;line-height:1.7;">{p['descricao']}</p>
          <hr style="border-color:#E5E7EB;">
          <div style="display:flex;gap:24px;">
            <div>
              <div style="font-size:11px;color:#4B5563;text-transform:uppercase;letter-spacing:.06em;">Alocação típica</div>
              <div style="font-weight:600;color:#111827;margin-top:3px;">{p['alocacao']}</div>
            </div>
            <div>
              <div style="font-size:11px;color:#4B5563;text-transform:uppercase;letter-spacing:.06em;">Retorno histórico médio</div>
              <div style="font-weight:600;color:#111827;margin-top:3px;">{p['retorno_esperado']}</div>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # Resumo das respostas
    st.markdown("**Suas respostas:**")
    for i, (q, sc) in enumerate(zip(QUESTIONS, scores)):
        resposta = next(o["texto"] for o in q["opcoes"] if o["score"] == sc)
        st.markdown(
            f'<div class="card-cinza"><b>P{i+1}:</b> {q["titulo"]}<br>'
            f'<span style="color:#111827;">Resposta: {resposta}</span></div>',
            unsafe_allow_html=True)

    # Comparativo de perfis
    with st.expander("Ver todos os perfis e pontuações"):
        cols = st.columns(4)
        for col, (nome, pf) in zip(cols, PERFIS.items()):
            destaque = nome == perfil_nome
            border = "2px solid #111827" if destaque else "1px solid #E5E7EB"
            col.markdown(f"""
            <div style="border:{border};border-radius:12px;padding:14px;text-align:center;
                        background:#FFFFFF;">
              <div style="font-weight:600;font-size:13px;color:#111827;">{nome}</div>
              <div style="font-size:11px;color:#4B5563;">{pf['score_min']}–{pf['score_max']} pts</div>
              {'<div style="font-size:11px;font-weight:600;color:#111827;margin-top:4px;">(seu perfil)</div>' if destaque else ''}
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("Refazer o quiz"):
            st.session_state.etapa = "quiz"
            st.session_state.q_idx = 0
            st.session_state.scores = []
            st.rerun()
    with col2:
        if st.button("Ver ativos recomendados", type="primary"):
            st.session_state.etapa = "ativos"
            st.session_state.ativos_selecionados = []
            st.rerun()


