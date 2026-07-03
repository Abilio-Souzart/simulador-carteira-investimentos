"""Etapa 6 — Projeção e estresse da carteira, calculadora de meta e comparador."""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd

from constants import TEXT_COLOR
from data import ATIVOS, PERFIS, CENARIOS, RISCO_COR
from finance import (
    retorno_ponderado, projetar, risco_medio, label_risco,
    fmt_brl, fmt_pct, ativos_do_perfil,
)
from charts import (
    grafico_projecao, grafico_cenarios_barra, grafico_barras_anuais,
    grafico_rosca, LAYOUT_BASE, AXIS_BASE,
)


def view_projecao() -> None:
    pesos = st.session_state.get("pesos", {})
    perfil_nome = st.session_state.perfil
    p = PERFIS[perfil_nome]
    ativo_map = {a["id"]: a for a in ATIVOS}

    st.markdown("## Projeção e Estresse da Carteira")

    # Parâmetros
    with st.expander("Parâmetros da simulação", expanded=True):
        pc1, pc2, pc3 = st.columns(3)
        with pc1:
            inicial = st.number_input("Valor inicial (R$)", min_value=100.0,
                                       max_value=10_000_000.0, value=10_000.0, step=1000.0)
        with pc2:
            aporte = st.number_input("Aporte mensal (R$)", min_value=0.0,
                                      max_value=100_000.0, value=0.0, step=100.0)
        with pc3:
            horizonte = st.slider("Horizonte de tempo (anos)", 1, 30, 10)

    ret_base = retorno_ponderado(pesos)
    final_base = projetar(inicial, ret_base, horizonte, aporte)[-1]
    total_aportado = inicial + aporte * 12 * horizonte
    ganho_juros = final_base - total_aportado
    risco_sc = risco_medio(pesos)
    rl = label_risco(risco_sc)

    # Cards de métricas
    st.markdown("---")
    st.markdown("**Resumo (Cenário Base)**")
    mc1, mc2, mc3, mc4 = st.columns(4)
    mc1.markdown(f'<div class="metric-box"><div class="metric-label">Retorno anual (base)</div><div class="metric-val" style="color:#111827;">{fmt_pct(ret_base)}</div></div>', unsafe_allow_html=True)
    mc2.markdown(f'<div class="metric-box"><div class="metric-label">Valor em {horizonte} anos</div><div class="metric-val">{fmt_brl(final_base)}</div></div>', unsafe_allow_html=True)
    mc3.markdown(f'<div class="metric-box"><div class="metric-label">Ganho com juros compostos</div><div class="metric-val" style="color:#1D9E75;">{fmt_brl(ganho_juros)}</div></div>', unsafe_allow_html=True)
    mc4.markdown(f'<div class="metric-box"><div class="metric-label">Risco ponderado</div><div class="metric-val" style="color:#111827;">{rl}</div></div>', unsafe_allow_html=True)

    # Gráfico de projeção + comparativo cenários
    st.markdown("---")
    st.markdown("**Projeção nos 3 cenários**")
    gc1, gc2 = st.columns([2, 1])
    with gc1:
        st.plotly_chart(grafico_projecao(pesos, horizonte, inicial, aporte),
                        use_container_width=True, config={"displayModeBar": False})
    with gc2:
        st.plotly_chart(grafico_cenarios_barra(pesos, inicial, horizonte),
                        use_container_width=True, config={"displayModeBar": False})
        for nome_cen, cfg in CENARIOS.items():
            ret = retorno_ponderado(pesos, cfg["mult"])
            final = projetar(inicial, ret, horizonte, aporte)[-1]
            st.markdown(
                f'<p style="font-size:13px;margin:4px 0;">'
                f'<span style="color:#111827;font-weight:600;">{nome_cen}</span>'
                f' → {fmt_brl(final)}</p>',
                unsafe_allow_html=True)
        st.caption(f'Otimista: +40% sobre média histórica  \nPessimista: 55% da média histórica')

    # Barras anuais
    st.markdown("---")
    st.markdown("**Evolução anual — Cenário Base**")
    st.plotly_chart(grafico_barras_anuais(pesos, horizonte, inicial, aporte),
                    use_container_width=True, config={"displayModeBar": False})

    # Tabela detalhada
    st.markdown("---")
    st.markdown("**Tabela de projeção detalhada**")
    marcos = [y for y in [1, 2, 3, 5, 10, 15, 20, 25, 30] if y <= horizonte]
    linhas = []
    for y in marcos:
        aport_total = inicial + aporte * 12 * y
        linha = {"Ano": y, "Total aportado": fmt_brl(aport_total)}
        for nome_cen, cfg in CENARIOS.items():
            ret = retorno_ponderado(pesos, cfg["mult"])
            val = projetar(inicial, ret, y, aporte)[-1]
            ganho_p = (val / aport_total - 1) * 100 if aport_total else 0
            linha[f"{nome_cen} (valor)"] = fmt_brl(val)
            linha[f"{nome_cen} (ganho %)"] = f"{ganho_p:.1f}%"
        linhas.append(linha)
    st.dataframe(pd.DataFrame(linhas).set_index("Ano"), use_container_width=True)

    # Efeito dos aportes mensais
    st.markdown("---")
    with st.expander("Impacto dos aportes mensais", expanded=False):
        valores_aporte = [0, 200, 500, 1000, 2000, 5000]
        fig_ap = go.Figure()
        for ap_v in valores_aporte:
            vals = projetar(inicial, ret_base, horizonte, ap_v)
            fig_ap.add_trace(go.Scatter(
                x=list(range(horizonte + 1)), y=vals,
                name=f"R$ {ap_v:,.0f}/mês",
                mode="lines", line=dict(width=2),
                hovertemplate=f"Aporte R$ {ap_v:,.0f}<br>Ano %{{x}}: R$ %{{y:,.0f}}<extra></extra>",
            ))
        fig_ap.update_layout(**LAYOUT_BASE, height=300,
            xaxis=dict(**AXIS_BASE, title="Anos"),
            yaxis=dict(**AXIS_BASE, title="Patrimônio (R$)", tickformat=",.0f"),
            legend=dict(orientation="h", y=1.1, font=dict(color=TEXT_COLOR)),
        )
        st.plotly_chart(fig_ap, use_container_width=True, config={"displayModeBar": False})

    # Análise de sensibilidade
    with st.expander("Análise de sensibilidade — variação do retorno", expanded=False):
        st.markdown("O que acontece se o retorno real for diferente do estimado?")
        deltas = [-0.06, -0.04, -0.02, 0, 0.02, 0.04, 0.06]
        rows = []
        for d in deltas:
            r = max(ret_base + d, 0.001)
            f = projetar(inicial, r, horizonte, aporte)[-1]
            rows.append({
                "Variação": f"{'+' if d >= 0 else ''}{d*100:.0f}%",
                "Retorno efetivo": fmt_pct(r),
                f"Patrimônio em {horizonte} anos": fmt_brl(f),
                "Diferença vs. Base": f"{'+' if f >= final_base else ''}{fmt_brl(f - final_base)}",
            })
        st.dataframe(pd.DataFrame(rows).set_index("Variação"), use_container_width=True)

    # Composição detalhada
    st.markdown("---")
    dc1, dc2 = st.columns([1, 2])
    with dc1:
        st.markdown("**Composição da carteira**")
        st.plotly_chart(grafico_rosca(pesos), use_container_width=True, config={"displayModeBar": False})
    with dc2:
        st.markdown("**Contribuição de cada ativo**")
        for aid, pct in sorted(pesos.items(), key=lambda x: -x[1]):
            if pct == 0:
                continue
            a = ativo_map[aid]
            contrib_retorno = a["retorno_aa"] * pct / 100
            rc = RISCO_COR.get(a["risco"], "#6B7280")
            st.markdown(f"""
            <div class="card-cinza">
              <div style="font-weight:600;font-size:14px;">{a['nome']}
                <span style="font-size:11px;background:#F3F4F6;color:#111827;
                             padding:2px 8px;border-radius:999px;margin-left:6px;">{a['categoria']}</span>
              </div>
              <div style="font-size:12px;color:#374151;margin-top:3px;">
                Peso: <b>{pct}%</b> &nbsp;|&nbsp;
                Retorno base: <b>{fmt_pct(a['retorno_aa'])}</b> &nbsp;|&nbsp;
                Contribuição p/ carteira: <b>{fmt_pct(contrib_retorno)}</b>
              </div>
              <div style="font-size:12px;margin-top:2px;">
                Risco: <span style="color:{rc};font-weight:700;">{a['risco']}</span>
              </div>
            </div>
            """, unsafe_allow_html=True)

    # Disclaimer
    st.markdown("""
    <div class="disclaimer" style="margin-top:24px;">
    Aviso importante: as projeções são estimativas baseadas em médias históricas de cada
    classe de ativo e <b>não constituem recomendação de investimento</b>. Rentabilidade passada não
    garante resultados futuros. Os retornos usados são: Tesouro Selic ~10,5% a.a., CDB ~11,5% a.a.,
    LCI/LCA ~11,2% a.a., Tesouro IPCA+ ~13% a.a., FIIs ~14,5% a.a., Ações B3 ~16% a.a.,
    ETF S&P 500 ~25% a.a., Multimercado ~13,5% a.a., Cripto ~30% a.a.*.
    Consulte um assessor de investimentos certificado antes de tomar decisões financeiras.
    </div>
    """, unsafe_allow_html=True)

    # ─────────────────────────────────────────────────────────────────────
    #  FEATURE 2 — META FINANCEIRA
    # ─────────────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("## Calculadora de Meta")

    with st.expander("Quanto preciso para chegar lá?", expanded=False):
        mg1, mg2 = st.columns(2)
        with mg1:
            meta_valor = st.number_input(
                "Valor da meta (R$)",
                min_value=1_000.0, max_value=50_000_000.0,
                value=500_000.0, step=10_000.0,
                key="meta_valor"
            )
            meta_inicial = st.number_input(
                "Capital inicial disponível (R$)",
                min_value=0.0, max_value=10_000_000.0,
                value=10_000.0, step=1_000.0,
                key="meta_inicial"
            )
        with mg2:
            meta_prazo = st.slider(
                "Prazo desejado (anos)", 1, 40, 15,
                key="meta_prazo"
            )
            meta_aporte_fixo = st.number_input(
                "Aporte mensal disponível (R$) — deixe 0 para calcular",
                min_value=0.0, max_value=100_000.0,
                value=0.0, step=100.0,
                key="meta_aporte_fixo"
            )

        ret_meta = retorno_ponderado(pesos)
        taxa_mensal = (1 + ret_meta) ** (1/12) - 1

        # Modo A: calcular aporte necessário para atingir a meta no prazo
        meses = meta_prazo * 12
        fv_inicial = meta_inicial * (1 + taxa_mensal) ** meses

        if fv_inicial >= meta_valor:
            aporte_necessario = 0.0
        elif taxa_mensal > 0:
            # FV = PV*(1+r)^n + PMT * [((1+r)^n - 1) / r]
            fator = ((1 + taxa_mensal) ** meses - 1) / taxa_mensal
            aporte_necessario = max(0.0, (meta_valor - fv_inicial) / fator)
        else:
            aporte_necessario = max(0.0, (meta_valor - fv_inicial) / meses)

        # Modo B: com aporte fixo, calcular prazo necessário
        if meta_aporte_fixo > 0 and taxa_mensal > 0:
            saldo = meta_inicial
            meses_necessarios = 0
            while saldo < meta_valor and meses_necessarios < 12 * 50:
                saldo = saldo * (1 + taxa_mensal) + meta_aporte_fixo
                meses_necessarios += 1
            anos_necessarios = meses_necessarios / 12
        else:
            anos_necessarios = None

        ra1, ra2, ra3 = st.columns(3)
        ra1.markdown(f"""
        <div class="metric-box">
          <div class="metric-label">Retorno anual da carteira</div>
          <div class="metric-val" style="color:#111827;">{fmt_pct(ret_meta)}</div>
        </div>""", unsafe_allow_html=True)

        ra2.markdown(f"""
        <div class="metric-box">
          <div class="metric-label">Aporte mensal necessário</div>
          <div class="metric-val" style="color:#111827;">{fmt_brl(aporte_necessario)}</div>
        </div>""", unsafe_allow_html=True)

        if anos_necessarios is not None:
            ra3.markdown(f"""
            <div class="metric-box">
              <div class="metric-label">Prazo com R$ {meta_aporte_fixo:,.0f}/mês</div>
              <div class="metric-val" style="color:#111827;">{anos_necessarios:.1f} anos</div>
            </div>""", unsafe_allow_html=True)
        else:
            ra3.markdown(f"""
            <div class="metric-box">
              <div class="metric-label">Informe um aporte fixo</div>
              <div class="metric-val" style="color:#64748B;">—</div>
            </div>""", unsafe_allow_html=True)

        st.caption(
            f"Meta: {fmt_brl(meta_valor)} em {meta_prazo} anos "
            f"| Capital inicial: {fmt_brl(meta_inicial)} "
            f"| Retorno usado: {fmt_pct(ret_meta)} a.a. (carteira atual)"
        )

    # ─────────────────────────────────────────────────────────────────────
    #  FEATURE 1 — COMPARADOR DE CARTEIRAS
    # ─────────────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("## Comparador de Carteiras")

    with st.expander("Comparar com outra alocação", expanded=False):
        st.markdown(
            '<p style="color:#4B5563;font-size:13px;">'
            'Monte uma segunda carteira para comparar retorno, risco e projeção lado a lado.'
            '</p>', unsafe_allow_html=True
        )

        ativos_comp = ativos_do_perfil(st.session_state.perfil)

        # Sliders da carteira B
        st.markdown("**Carteira B — ajuste os pesos:**")
        pesos_b = {}
        cols_comp = st.columns(3)
        for i, a in enumerate(ativos_comp):
            with cols_comp[i % 3]:
                v = st.slider(
                    f"{a['nome']}",
                    0, 100, 0, 1,
                    key=f"comp_{a['id']}",
                    format="%d%%"
                )
                pesos_b[a["id"]] = v

        total_b = sum(pesos_b.values())
        if total_b == 0:
            st.info("Ajuste os pesos da Carteira B para ver a comparação.")
        else:
            # Normalizar para 100% para comparação justa
            pesos_b_norm = {k: v / total_b * 100 for k, v in pesos_b.items() if v > 0}

            ret_a  = retorno_ponderado(pesos)
            ret_b  = retorno_ponderado(pesos_b_norm)
            risc_a = label_risco(risco_medio(pesos))
            risc_b = label_risco(risco_medio(pesos_b_norm))

            # Tabela comparativa
            ca1, ca2, ca3 = st.columns(3)
            ca1.markdown(f"""
            <div class="metric-box">
              <div class="metric-label">Retorno A</div>
              <div class="metric-val" style="color:#111827;">{fmt_pct(ret_a)}</div>
            </div>""", unsafe_allow_html=True)
            ca2.markdown(f"""
            <div class="metric-box">
              <div class="metric-label">Retorno B</div>
              <div class="metric-val" style="color:#111827;">{fmt_pct(ret_b)}</div>
            </div>""", unsafe_allow_html=True)
            diff_ret = ret_b - ret_a
            ca3.markdown(f"""
            <div class="metric-box">
              <div class="metric-label">Diferença (B - A)</div>
              <div class="metric-val" style="color:#111827;">
                {'+' if diff_ret >= 0 else ''}{fmt_pct(diff_ret)}
              </div>
            </div>""", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # Gráfico projeção comparativo
            horizonte_comp = horizonte  # reutiliza o horizonte da seção de projeção
            fig_comp = go.Figure()
            for label_c, pw, cor_c in [
                ("Carteira A (atual)", pesos, "#7C3AED"),
                ("Carteira B",         pesos_b_norm, "#0F9D6E"),
            ]:
                ret_c = retorno_ponderado(pw)
                vals  = projetar(inicial, ret_c, horizonte_comp, aporte)
                fig_comp.add_trace(go.Scatter(
                    x=list(range(horizonte_comp + 1)), y=vals,
                    name=label_c,
                    line=dict(color=cor_c, width=2.5),
                    mode="lines",
                    hovertemplate=f"<b>{label_c}</b> — Ano %{{x}}: R$ %{{y:,.0f}}<extra></extra>",
                ))
            fig_comp.update_layout(
                **LAYOUT_BASE, height=320,
                xaxis=dict(**AXIS_BASE, title="Anos"),
                yaxis=dict(**AXIS_BASE, title="Patrimônio (R$)", tickformat=",.0f"),
                legend=dict(orientation="h", y=1.1, font=dict(color=TEXT_COLOR)),
            )
            st.plotly_chart(fig_comp, use_container_width=True,
                            config={"displayModeBar": False})

            # Tabela final A vs B
            marcos_comp = [y for y in [1, 3, 5, 10, 15, 20] if y <= horizonte_comp]
            linhas_comp = []
            for y in marcos_comp:
                val_a = projetar(inicial, ret_a, y, aporte)[-1]
                val_b = projetar(inicial, ret_b, y, aporte)[-1]
                linhas_comp.append({
                    "Ano": y,
                    "Carteira A": fmt_brl(val_a),
                    "Carteira B": fmt_brl(val_b),
                    "Diferença":  f"{'+' if val_b >= val_a else ''}{fmt_brl(val_b - val_a)}",
                })
            st.dataframe(
                pd.DataFrame(linhas_comp).set_index("Ano"),
                use_container_width=True
            )
            st.caption(
                f"Carteira A: {fmt_pct(ret_a)} a.a., risco {risc_a}  |  "
                f"Carteira B: {fmt_pct(ret_b)} a.a. (normalizado para 100%), risco {risc_b}"
            )

    st.markdown("---")
    col_v, col_r = st.columns([1, 1])
    with col_v:
        if st.button("Ajustar alocação"):
            st.session_state.etapa = "alocacao"
            st.rerun()
    with col_r:
        if st.button("Simular novo perfil", type="primary"):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()
