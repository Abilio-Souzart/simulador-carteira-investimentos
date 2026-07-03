"""Etapa 5 — Alocação da carteira: sliders de peso por ativo + gráfico de rosca."""

import streamlit as st
import pandas as pd

from data import ATIVOS, RISCO_COR
from finance import retorno_ponderado, risco_medio, label_risco, fmt_pct
from charts import grafico_rosca


def view_alocacao() -> None:
    pesos = st.session_state.get("pesos", {})
    selecionados = st.session_state.get("ativos_selecionados", [])
    ativo_map = {a["id"]: a for a in ATIVOS}

    st.markdown("## Monte sua alocação")
    st.markdown('<p style="color:#374151;font-size:14px;">Ajuste os sliders para distribuir seu capital. O total deve somar exatamente <b>100%</b>.</p>', unsafe_allow_html=True)

    col_s, col_d = st.columns([3, 2], gap="large")

    novos_pesos = {}
    with col_s:
        for aid in selecionados:
            ativo = ativo_map.get(aid)
            if not ativo:
                continue
            rc = RISCO_COR.get(ativo["risco"], "#6B7280")
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:10px;margin-bottom:4px;">
              <span style="font-size:14px;font-weight:600;">{ativo['nome']}</span>
              <span style="font-size:11px;background:#F3F4F6;color:#111827;
                           padding:2px 8px;border-radius:999px;">{ativo['categoria']}</span>
              <span style="font-size:11px;color:{rc};font-weight:700;">{ativo['risco']}</span>
            </div>
            """, unsafe_allow_html=True)

            val = st.slider(
                label=ativo["nome"],
                min_value=0, max_value=100, step=1,
                value=pesos.get(aid, 0),
                key=f"sl_{aid}",
                label_visibility="collapsed",
                format="%d%%",
            )
            novos_pesos[aid] = val
            st.markdown("<br>", unsafe_allow_html=True)

        st.session_state.pesos = novos_pesos

        total = sum(novos_pesos.values())
        diff  = total - 100
        if total == 100:
            msg = "Perfeito! Total: 100%"
        elif total > 100:
            msg = f"Reduza {diff}% — total atual: {total}%"
        else:
            msg = f"Adicione {-diff}% — total atual: {total}%"

        st.markdown(f"""
        <div style="background:#F9FAFB;border-radius:10px;padding:14px 18px;
                    display:flex;justify-content:space-between;align-items:center;">
          <span style="font-weight:600;color:#111827;">{msg}</span>
          <span style="font-size:24px;font-weight:700;color:#111827;">{total}%</span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        if total != 100:
            if st.button("Distribuir igualmente"):
                n = len(selecionados)
                iguais = {aid: 100 // n for aid in selecionados}
                iguais[selecionados[-1]] += 100 - (100 // n) * n
                st.session_state.pesos = iguais
                st.rerun()

    with col_d:
        if any(v > 0 for v in novos_pesos.values()):
            st.plotly_chart(grafico_rosca(novos_pesos),
                            use_container_width=True, config={"displayModeBar": False})

        total = sum(novos_pesos.values())
        if total == 100:
            ret_base = retorno_ponderado(novos_pesos)
            risco_sc = risco_medio(novos_pesos)
            rl = label_risco(risco_sc)
            rc = RISCO_COR.get(rl, "#6B7280")
            st.markdown(f"""
            <div class="metric-box" style="margin-bottom:10px;">
              <div class="metric-label">Retorno anual estimado</div>
              <div class="metric-val" style="color:#111827;">{fmt_pct(ret_base)}</div>
            </div>
            <div class="metric-box">
              <div class="metric-label">Risco médio ponderado</div>
              <div class="metric-val" style="color:{rc};">{rl}</div>
            </div>
            """, unsafe_allow_html=True)

    # Tabela resumo
    total_final = sum(novos_pesos.values())
    if total_final == 100:
        st.markdown("---")
        st.markdown("**Resumo da carteira:**")
        dados_tabela = []
        for aid, pct in novos_pesos.items():
            if pct == 0:
                continue
            a = ativo_map[aid]
            dados_tabela.append({
                "Ativo": a['nome'],
                "Categoria": a["categoria"],
                "Peso": f"{pct}%",
                "Retorno base": fmt_pct(a["retorno_aa"]),
                "Contribuição": fmt_pct(a["retorno_aa"] * pct / 100),
                "Risco": a["risco"],
                "Liquidez": a["liquidez"],
            })
        st.dataframe(pd.DataFrame(dados_tabela).set_index("Ativo"),
                     use_container_width=True, hide_index=False)

    st.markdown("---")
    col_v, col_p = st.columns([1, 1])
    with col_v:
        if st.button("Voltar aos ativos"):
            st.session_state.etapa = "ativos"
            st.rerun()
    with col_p:
        if st.button("Ver projeção", type="primary", disabled=(total_final != 100)):
            st.session_state.etapa = "projecao"
            st.rerun()


