"""
Lógica financeira pura: cálculo de perfil, retorno ponderado, projeção
de juros compostos, risco médio e formatação de números.

Nenhuma chamada a `streamlit` deve existir aqui — isso mantém essas
funções fáceis de testar isoladamente (ex.: com pytest).
"""

from data import ATIVOS, PERFIS

def calcular_perfil(scores: list[int]) -> str:
    """Soma os scores e retorna o nome do perfil."""
    total = sum(scores)
    for nome, p in PERFIS.items():
        if p["score_min"] <= total <= p["score_max"]:
            return nome
    return "Agressivo"


def ativos_do_perfil(perfil: str) -> list[dict]:
    return [a for a in ATIVOS if perfil in a["perfis"]]


def retorno_ponderado(pesos: dict[str, float], mult: float = 1.0) -> float:
    """Retorno anual ponderado da carteira."""
    ativo_map = {a["id"]: a for a in ATIVOS}
    total = sum(pesos.values())
    if total == 0:
        return 0.0
    return sum(
        (pct / total) * ativo_map[aid]["retorno_aa"]
        for aid, pct in pesos.items()
        if aid in ativo_map
    ) * mult


def projetar(inicial: float, retorno_aa: float, anos: int, aporte_mensal: float = 0.0) -> list[float]:
    """Juros compostos com aportes mensais opcionais. Retorna lista [ano0 .. anoN]."""
    taxa_mensal = (1 + retorno_aa) ** (1 / 12) - 1
    valores = [inicial]
    saldo = inicial
    for _ in range(anos):
        for _ in range(12):
            saldo = saldo * (1 + taxa_mensal) + aporte_mensal
        valores.append(round(saldo, 2))
    return valores


def risco_medio(pesos: dict[str, float]) -> float:
    ativo_map = {a["id"]: a for a in ATIVOS}
    total = sum(pesos.values()) or 1
    return sum(
        (pct / total) * ativo_map[aid]["risco_nivel"]
        for aid, pct in pesos.items()
        if aid in ativo_map
    )


def label_risco(score: float) -> str:
    if score < 1.5:  return "Baixo"
    if score < 2.5:  return "Médio"
    if score < 3.5:  return "Alto"
    return "Muito Alto"


def fmt_brl(v: float) -> str:
    return f"R$ {v:,.0f}".replace(",", "X").replace(".", ",").replace("X", ".")


def fmt_pct(v: float) -> str:
    return f"{v * 100:.1f}%"

