"""
Construção dos gráficos Plotly usados na aplicação (rosca de alocação,
projeção em 3 cenários, comparativo de cenários e evolução anual).

Todos os textos (eixos, legendas, rótulos) usam fonte escura (TEXT_COLOR)
para garantir contraste sobre o fundo branco da aplicação.
"""

import plotly.graph_objects as go

from constants import TEXT_COLOR
from data import ATIVOS, CENARIOS
from finance import retorno_ponderado, projetar, fmt_brl

def _rgba(hex_c: str, a: float = 0.1) -> str:
    h = hex_c.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return f"rgba({r},{g},{b},{a})"

LAYOUT_BASE = dict(
    font=dict(family="sans-serif", size=12, color=TEXT_COLOR),
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    margin=dict(l=10, r=10, t=30, b=10),
)

AXIS_BASE = dict(
    gridcolor="#E5E7EB",
    color=TEXT_COLOR,
    tickfont=dict(color=TEXT_COLOR),
    title_font=dict(color=TEXT_COLOR),
    linecolor="#D1D5DB",
)


def grafico_rosca(pesos: dict) -> go.Figure:
    ativo_map = {a["id"]: a for a in ATIVOS}
    labels = [ativo_map[aid]["nome"] for aid, p in pesos.items() if p > 0]
    values = [p for p in pesos.values() if p > 0]
    colors = [ativo_map[aid]["cor_grafico"] for aid, p in pesos.items() if p > 0]
    fig = go.Figure(go.Pie(
        labels=labels, values=values, hole=0.52,
        marker=dict(colors=colors, line=dict(color="#FFFFFF", width=2)),
        textinfo="percent+label", textfont=dict(size=11, color=TEXT_COLOR),
        hovertemplate="<b>%{label}</b><br>%{value:.0f}%<extra></extra>",
    ))
    fig.update_layout(**LAYOUT_BASE, height=300, showlegend=False,
        annotations=[dict(text="Carteira", x=0.5, y=0.5,
                          font=dict(size=14, color=TEXT_COLOR), showarrow=False)])
    return fig


def grafico_projecao(pesos: dict, anos: int, inicial: float, aporte: float) -> go.Figure:
    fig = go.Figure()
    for nome_cen, cfg in CENARIOS.items():
        ret = retorno_ponderado(pesos, cfg["mult"])
        vals = projetar(inicial, ret, anos, aporte)
        fig.add_trace(go.Scatter(
            x=list(range(anos + 1)), y=vals,
            name=nome_cen,
            line=dict(color=cfg["cor"], width=2.5),
            mode="lines",
            fill="tozeroy" if nome_cen == "Base" else "none",
            fillcolor=_rgba(cfg["cor"], 0.07),
            hovertemplate=f"<b>{nome_cen}</b> — Ano %{{x}}: R$ %{{y:,.0f}}<extra></extra>",
        ))
    fig.update_layout(**LAYOUT_BASE, height=340,
        xaxis=dict(**AXIS_BASE, title="Anos", tickmode="linear", dtick=max(1, anos//10)),
        yaxis=dict(**AXIS_BASE, title="Patrimônio (R$)", tickformat=",.0f"),
        legend=dict(orientation="h", y=1.08, font=dict(color=TEXT_COLOR)),
    )
    return fig


def grafico_cenarios_barra(pesos: dict, inicial: float, anos: int) -> go.Figure:
    nomes, valores, cores = [], [], []
    for nome_cen, cfg in CENARIOS.items():
        ret = retorno_ponderado(pesos, cfg["mult"])
        final = projetar(inicial, ret, anos)[-1]
        nomes.append(nome_cen)
        valores.append(final)
        cores.append(cfg["cor"])
    fig = go.Figure(go.Bar(
        x=nomes, y=valores, marker_color=cores,
        text=[fmt_brl(v) for v in valores],
        textposition="outside", textfont=dict(color=TEXT_COLOR), width=0.4,
        hovertemplate="<b>%{x}</b><br>R$ %{y:,.0f}<extra></extra>",
    ))
    fig.update_layout(**LAYOUT_BASE, height=280, showlegend=False,
        yaxis=dict(**AXIS_BASE, title="R$", tickformat=",.0f"),
        xaxis=dict(**AXIS_BASE),
    )
    return fig


def grafico_barras_anuais(pesos: dict, anos: int, inicial: float, aporte: float) -> go.Figure:
    ret = retorno_ponderado(pesos, 1.0)
    vals = projetar(inicial, ret, min(anos, 15), aporte)
    xs = ["Hoje"] + [f"Ano {i}" for i in range(1, len(vals))]
    cores = ["#534AB7"] + ["#7F77DD"] * (len(vals) - 2) + ["#1D9E75"]
    fig = go.Figure(go.Bar(
        x=xs, y=vals, marker_color=cores,
        text=[f"R${v/1000:.0f}k" for v in vals],
        textposition="outside", textfont=dict(size=9, color=TEXT_COLOR),
        hovertemplate="<b>%{x}</b><br>R$ %{y:,.0f}<extra></extra>",
    ))
    fig.update_layout(**LAYOUT_BASE, height=300, showlegend=False,
        xaxis=dict(**AXIS_BASE, tickangle=-40),
        yaxis=dict(**AXIS_BASE, title="R$", tickformat=",.0f"),
    )
    return fig

