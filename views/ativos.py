"""Etapa 4 — Seleção de ativos recomendados para o perfil do investidor."""

import streamlit as st

from data import ATIVOS, PERFIS, RISCO_COR
from finance import ativos_do_perfil, fmt_pct


def view_ativos() -> None:
    perfil_nome = st.session_state.perfil
    p = PERFIS[perfil_nome]
    disponiveis = ativos_do_perfil(perfil_nome)
    selecionados = st.session_state.get("ativos_selecionados", [])

    st.markdown("## Ativos recomendados para o seu perfil")

    col_badge, col_dica = st.columns([1, 2])
    with col_badge:
        st.markdown(
            f'<div style="display:inline-flex;align-items:center;gap:8px;padding:8px 18px;'
            f'background:#F9FAFB;border:1px solid #E5E7EB;border-radius:999px;font-weight:600;color:#111827;">'
            f'Perfil: {perfil_nome}</div>',
            unsafe_allow_html=True)
    with col_dica:
        st.info(f"**Alocação típica do seu perfil:** {p['alocacao']}  \nSelecione os ativos que deseja incluir (mínimo 1).")

    st.markdown("---")
    st.markdown(f"**{len(disponiveis)} ativos disponíveis para o perfil {perfil_nome}:**")
    st.markdown("<br>", unsafe_allow_html=True)

    # Grid 3 colunas
    for linha in range(0, len(disponiveis), 3):
        lote = disponiveis[linha:linha + 3]
        colunas = st.columns(3)
        for col, ativo in zip(colunas, lote):
            with col:
                selecionado = ativo["id"] in selecionados
                borda = "2px solid #111827" if selecionado else "1.5px solid #E5E7EB"
                rc = RISCO_COR.get(ativo["risco"], "#6B7280")
                marca_selecao = (
                    '<span style="font-size:11px;font-weight:700;color:#111827;">Selecionado — </span>'
                    if selecionado else ""
                )

                st.markdown(f"""
                <div style="border:{borda};border-radius:12px;padding:14px;
                            background:#FFFFFF;min-height:210px;margin-bottom:4px;">
                  <span style="background:#F3F4F6;color:#111827;
                               font-size:11px;font-weight:600;padding:3px 10px;
                               border-radius:999px;">{ativo['categoria']}</span>
                  <div style="font-weight:600;font-size:14px;color:#111827;margin-top:10px;">{marca_selecao}{ativo['nome']}</div>
                  <div style="font-size:12px;color:#374151;margin-top:5px;line-height:1.5;">
                    {ativo['descricao']}
                  </div>
                  <div style="margin-top:10px;border-top:1px solid #E5E7EB;padding-top:8px;">
                    <span style="font-size:11px;color:#374151;">
                      Retorno: <b>{fmt_pct(ativo['retorno_aa'])}</b> a.a. &nbsp;|&nbsp;
                      Risco: <span style="color:{rc};font-weight:700;">{ativo['risco']}</span>
                    </span><br>
                    <span style="font-size:11px;color:#4B5563;">
                      Mínimo: {ativo['valor_minimo']} &nbsp;|&nbsp; Liquidez: {ativo['liquidez']}
                    </span>
                  </div>
                </div>
                """, unsafe_allow_html=True)

                label_btn = "Remover" if selecionado else "Adicionar"
                if st.button(label_btn, key=f"btn_{ativo['id']}", use_container_width=True):
                    if selecionado:
                        selecionados = [x for x in selecionados if x != ativo["id"]]
                    else:
                        selecionados = selecionados + [ativo["id"]]
                    st.session_state.ativos_selecionados = selecionados
                    st.rerun()

                with st.expander("Detalhes"):
                    st.markdown(f'<p style="font-size:13px;">{ativo["detalhe"]}</p>', unsafe_allow_html=True)

    st.markdown("---")
    n_sel = len(selecionados)
    col_v, col_c, col_p = st.columns([1, 2, 1])
    with col_v:
        if st.button("Voltar ao perfil"):
            st.session_state.etapa = "perfil"
            st.rerun()
    with col_c:
        if n_sel > 0:
            nomes_sel = [a["nome"] for a in ATIVOS if a["id"] in selecionados]
            st.markdown(
                f'<p style="text-align:center;color:#111827;font-weight:600;padding-top:6px;">'
                f'{n_sel} selecionado(s): {", ".join(nomes_sel[:2])}{"..." if n_sel > 2 else ""}</p>',
                unsafe_allow_html=True)
        else:
            st.warning("Selecione pelo menos 1 ativo.")
    with col_p:
        if st.button("Montar carteira", type="primary", disabled=(n_sel == 0)):
            # Inicializa pesos iguais
            igual = 100 // n_sel
            pesos = {}
            for i, aid in enumerate(selecionados):
                pesos[aid] = igual if i < n_sel - 1 else 100 - igual * (n_sel - 1)
            st.session_state.pesos = pesos
            st.session_state.etapa = "alocacao"
            st.rerun()


