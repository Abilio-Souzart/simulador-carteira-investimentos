"""Etapa 1 — Tela de início: explica o fluxo da ferramenta."""

import streamlit as st


def view_inicio() -> None:
    st.markdown('<div class="titulo-principal">Simulador de Carteira de Investimentos</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitulo">Descubra seu perfil e monte sua estratégia de investimentos passo a passo</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([3, 2], gap="large")

    with col1:
        st.markdown("""
        <div class="card">
        <h4 style="margin-top:0;color:#111827;">Como funciona em 4 etapas</h4>
        </div>
        """, unsafe_allow_html=True)

        passos = [
            ("1", "Quiz de Perfil", "5 perguntas sobre seu objetivo, prazo, tolerância a perdas, reserva de emergência e experiência. A pontuação determina seu perfil de investidor."),
            ("2", "Seleção de Ativos", "Com base no seu perfil, você vê os ativos adequados — Tesouro Selic, CDB, FIIs, Ações, ETFs e mais — e escolhe quais quer na carteira."),
            ("3", "Alocação da Carteira", "Sliders para distribuir 100% do capital entre os ativos escolhidos. O gráfico de rosca atualiza em tempo real."),
            ("4", "Projeção e Estresse", "Configure valor inicial e aporte mensal. Veja o crescimento em 3 cenários (base, otimista, pessimista) com tabelas e análise de sensibilidade."),
        ]
        for num, titulo, desc in passos:
            st.markdown(f"""
            <div class="card-cinza" style="display:flex;gap:14px;align-items:flex-start;">
              <span style="font-size:16px;font-weight:700;color:#111827;background:#EEF0F3;
                           border-radius:999px;width:26px;height:26px;min-width:26px;
                           display:flex;align-items:center;justify-content:center;">{num}</span>
              <div>
                <div style="font-weight:600;font-size:14px;color:#111827;">{titulo}</div>
                <div style="font-size:13px;color:#374151;margin-top:3px;line-height:1.5;">{desc}</div>
              </div>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("""<div class="card" style="background:#FFFFFF;">
        <h4 style="margin-top:0;color:#111827;">O que você vai aprender</h4>""", unsafe_allow_html=True)

        topicos = [
            "Como identificar seu perfil de investidor",
            "Diferença entre Renda Fixa e Variável",
            "O que são: Tesouro Direto, CDB, FII, ETF",
            "A importância da diversificação",
            "Como os juros compostos trabalham por você",
            "Impacto do prazo e dos aportes mensais",
            "Como analisar risco vs. retorno",
            "Como estressar cenários de mercado",
        ]
        for t in topicos:
            st.markdown(f'<p style="font-size:13px;color:#374151;margin:5px 0;">— {t}</p>', unsafe_allow_html=True)

        st.markdown("""
        <div class="disclaimer">
        Aviso: ferramenta <b>educacional</b>. Retornos usados são baseados em médias históricas
        e não constituem recomendação de investimento.
        </div></div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Começar o Quiz", type="primary"):
        st.session_state.etapa = "quiz"
        st.session_state.q_idx = 0
        st.session_state.scores = []
        st.rerun()

