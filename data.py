"""
Dados estáticos da aplicação: perguntas do quiz, perfis de investidor,
catálogo de ativos, cenários de simulação e mapeamento de cores por risco.

Nenhuma lógica de cálculo ou de interface deve viver neste arquivo —
apenas estruturas de dados (listas/dicionários) hardcoded.
"""

# ── Perguntas do quiz de perfil ──
QUESTIONS = [
    {
        "titulo": "Qual é o seu principal objetivo com os investimentos?",
        "opcoes": [
            {"texto": "Preservar meu patrimônio com segurança",                 "score": 1},
            {"texto": "Complementar minha renda com rendimentos regulares",     "score": 2},
            {"texto": "Fazer meu dinheiro crescer no longo prazo",              "score": 3},
            {"texto": "Maximizar o retorno, mesmo aceitando mais risco",        "score": 4},
        ],
    },
    {
        "titulo": "Por quanto tempo você pretende deixar o dinheiro investido?",
        "opcoes": [
            {"texto": "Menos de 1 ano",      "score": 1},
            {"texto": "Entre 1 e 3 anos",    "score": 2},
            {"texto": "Entre 3 e 10 anos",   "score": 3},
            {"texto": "Mais de 10 anos",     "score": 4},
        ],
    },
    {
        "titulo": "Se sua carteira caísse 20% em um mês, o que você faria?",
        "opcoes": [
            {"texto": "Venderia tudo para não perder mais",             "score": 1},
            {"texto": "Ficaria preocupado, mas esperaria um pouco",     "score": 2},
            {"texto": "Manteria a carteira e aguardaria a recuperação", "score": 3},
            {"texto": "Aproveitaria a queda para comprar mais barato",  "score": 4},
        ],
    },
    {
        "titulo": "Você possui reserva de emergência (pelo menos 6 meses de despesas)?",
        "opcoes": [
            {"texto": "Não tenho reserva de emergência",  "score": 1},
            {"texto": "Sim, tenho reserva de emergência", "score": 3},
        ],
    },
    {
        "titulo": "Qual é a sua experiência com investimentos até hoje?",
        "opcoes": [
            {"texto": "Nunca investi, estou começando agora",         "score": 1},
            {"texto": "Tenho poupança ou CDB, mas pouco mais",        "score": 2},
            {"texto": "Já invisto em renda fixa e alguns fundos",     "score": 3},
            {"texto": "Já opero ações, FIIs e outros ativos variados","score": 4},
        ],
    },
]

# ── Perfis de investidor ──
PERFIS = {
    "Conservador": {
        "cor": "#0F6E56",
        "fundo": "#E1F5EE",
        "score_min": 5,
        "score_max": 9,
        "descricao": (
            "Você prioriza **segurança e previsibilidade**. "
            "Prefere retornos menores a correr risco de perder capital. "
            "Foco na preservação do que já foi conquistado."
        ),
        "alocacao": "80–100% em Renda Fixa",
        "retorno_esperado": "10–11% a.a.",
    },
    "Moderado": {
        "cor": "#185FA5",
        "fundo": "#E6F1FB",
        "score_min": 10,
        "score_max": 13,
        "descricao": (
            "Você aceita **alguma variação** para buscar retornos melhores, "
            "mas ainda valoriza estabilidade. Equilibra segurança e crescimento."
        ),
        "alocacao": "50–70% Renda Fixa · 30–50% Variável",
        "retorno_esperado": "11–13% a.a.",
    },
    "Arrojado": {
        "cor": "#534AB7",
        "fundo": "#EEEDFE",
        "score_min": 14,
        "score_max": 17,
        "descricao": (
            "Você tolera **volatilidade** em troca de maior potencial de retorno "
            "no longo prazo. Investe com horizonte amplo e paciência estratégica."
        ),
        "alocacao": "20–40% Renda Fixa · 60–80% Variável",
        "retorno_esperado": "13–16% a.a.",
    },
    "Agressivo": {
        "cor": "#993C1D",
        "fundo": "#FAECE7",
        "score_min": 18,
        "score_max": 20,
        "descricao": (
            "Você busca **máxima rentabilidade** e aceita perdas temporárias significativas. "
            "Perfil especulativo com visão de longo prazo e alta tolerância a risco."
        ),
        "alocacao": "0–20% Renda Fixa · 80–100% Variável",
        "retorno_esperado": "15–25% a.a.*",
    },
}

# ── Catálogo de ativos, cenários e cores de risco ──
ATIVOS = [
    {
        "id": "tesouro_selic",
        "nome": "Tesouro Selic",
        "categoria": "Renda Fixa",
        "cat_cor": "#0F6E56",
        "cat_fundo": "#E1F5EE",
        "retorno_aa": 0.105,          # 10,5% ao ano (SELIC histórica ~10-11%)
        "risco": "Baixo",
        "risco_nivel": 1,
        "valor_minimo": "R$ 30",
        "liquidez": "Diária",
        "perfis": ["Conservador", "Moderado", "Arrojado"],
        "descricao": "Título público federal atrelado à taxa SELIC. Liquidez diária e risco praticamente zero.",
        "detalhe": (
            "Disponível no Tesouro Direto. Ideal para reserva de emergência ou a "
            "parcela conservadora da carteira. A rentabilidade acompanha a taxa básica "
            "de juros (SELIC) definida pelo Banco Central."
        ),
        "cor_grafico": "#1D9E75",
    },
    {
        "id": "cdb_cdi",
        "nome": "CDB 110% CDI",
        "categoria": "Renda Fixa",
        "cat_cor": "#0F6E56",
        "cat_fundo": "#E1F5EE",
        "retorno_aa": 0.115,          # 11,5% ao ano
        "risco": "Baixo",
        "risco_nivel": 1,
        "valor_minimo": "R$ 1",
        "liquidez": "No vencimento",
        "perfis": ["Conservador", "Moderado", "Arrojado"],
        "descricao": "Certificado de Depósito Bancário com rendimento acima do CDI. Protegido pelo FGC.",
        "detalhe": (
            "Emitido por bancos, rende acima da poupança. Garantido pelo Fundo Garantidor "
            "de Crédito (FGC) até R$ 250 mil por instituição. Tributação regressiva de IR: "
            "22,5% (até 6 meses) → 15% (acima de 2 anos)."
        ),
        "cor_grafico": "#5DCAA5",
    },
    {
        "id": "lci_lca",
        "nome": "LCI / LCA",
        "categoria": "Renda Fixa",
        "cat_cor": "#0F6E56",
        "cat_fundo": "#E1F5EE",
        "retorno_aa": 0.112,          # 11,2% ao ano (isento IR)
        "risco": "Baixo",
        "risco_nivel": 1,
        "valor_minimo": "R$ 5.000",
        "liquidez": "No vencimento",
        "perfis": ["Conservador", "Moderado", "Arrojado"],
        "descricao": "Letras de Crédito Imobiliário/Agronegócio. Isentas de Imposto de Renda.",
        "detalhe": (
            "A isenção de IR torna as LCIs e LCAs mais rentáveis que CDBs para quem "
            "paga alíquotas altas. Também garantidas pelo FGC. Prazo mínimo de carência "
            "geralmente de 90 dias."
        ),
        "cor_grafico": "#9FE1CB",
    },
    {
        "id": "tesouro_ipca",
        "nome": "Tesouro IPCA+",
        "categoria": "Renda Fixa",
        "cat_cor": "#0F6E56",
        "cat_fundo": "#E1F5EE",
        "retorno_aa": 0.13,           # IPCA ~5% + juro real ~5-6% = ~13%
        "risco": "Médio",
        "risco_nivel": 2,
        "valor_minimo": "R$ 30",
        "liquidez": "No vencimento",
        "perfis": ["Moderado", "Arrojado", "Agressivo"],
        "descricao": "Título que paga inflação (IPCA) + taxa real. Protege o poder de compra.",
        "detalhe": (
            "Ideal para objetivos de longo prazo como aposentadoria ou compra de imóvel. "
            "Se vendido antes do vencimento, o preço varia com a marcação a mercado "
            "(pode gerar ganho ou perda). Taxa real atual: ~5-6% a.a."
        ),
        "cor_grafico": "#378ADD",
    },
    {
        "id": "fii",
        "nome": "Fundos Imobiliários (FII)",
        "categoria": "Renda Variável",
        "cat_cor": "#185FA5",
        "cat_fundo": "#E6F1FB",
        "retorno_aa": 0.145,          # ~14,5% (dividend yield ~8% + variação cota ~6%)
        "risco": "Médio",
        "risco_nivel": 2,
        "valor_minimo": "~R$ 100/cota",
        "liquidez": "D+2 (bolsa)",
        "perfis": ["Moderado", "Arrojado", "Agressivo"],
        "descricao": "Cotas de portfólios imobiliários negociadas em bolsa. Pagam dividendos mensais.",
        "detalhe": (
            "Rendimentos mensais isentos de IR para pessoa física. Dividend yield médio "
            "histórico: 7–9% a.a. + valorização das cotas. Exemplos: MXRF11 (papéis), "
            "HGLG11 (logística), KNRI11 (híbrido)."
        ),
        "cor_grafico": "#85B7EB",
    },
    {
        "id": "acoes_br",
        "nome": "Ações Brasileiras (B3)",
        "categoria": "Renda Variável",
        "cat_cor": "#185FA5",
        "cat_fundo": "#E6F1FB",
        "retorno_aa": 0.16,           # Ibovespa média histórica ~15-16% nominal
        "risco": "Alto",
        "risco_nivel": 3,
        "valor_minimo": "~R$ 10/ação",
        "liquidez": "D+2 (bolsa)",
        "perfis": ["Arrojado", "Agressivo"],
        "descricao": "Participação em empresas listadas na B3. Alta volatilidade, alto potencial.",
        "detalhe": (
            "Ibovespa historicamente rendeu ~15% a.a. nominal (1994–2023), mas com anos "
            "de -40% (2008) e +80% (2016). Horizonte mínimo recomendado: 5 anos. "
            "Exemplos: PETR4, VALE3, ITUB4, WEGE3."
        ),
        "cor_grafico": "#7F77DD",
    },
    {
        "id": "etf_sp500",
        "nome": "ETF S&P 500 (IVVB11)",
        "categoria": "Internacional",
        "cat_cor": "#534AB7",
        "cat_fundo": "#EEEDFE",
        "retorno_aa": 0.25,          # S&P 500 ~13% USD + câmbio ~2-3% BRL
        "risco": "Alto",
        "risco_nivel": 3,
        "valor_minimo": "~R$ 300/cota",
        "liquidez": "D+2 (bolsa)",
        "perfis": ["Arrojado", "Agressivo"],
        "descricao": "Exposição às 500 maiores empresas dos EUA via ETF listado na B3.",
        "detalhe": (
            "Inclui Apple, Microsoft, Nvidia, Amazon e Google. Exposição cambial ao dólar "
            "serve como proteção (hedge). S&P 500 retornou ~13% a.a. em USD (1993–2023). "
            "IVVB11 é o ETF mais negociado na B3 nessa categoria."
        ),
        "cor_grafico": "#AFA9EC",
    },
    {
        "id": "multimercado",
        "nome": "Fundo Multimercado",
        "categoria": "Fundos",
        "cat_cor": "#854F0B",
        "cat_fundo": "#FAEEDA",
        "retorno_aa": 0.135,          # CDI + 2-3% = ~13,5%
        "risco": "Médio",
        "risco_nivel": 2,
        "valor_minimo": "R$ 500",
        "liquidez": "D+30 (média)",
        "perfis": ["Moderado", "Arrojado", "Agressivo"],
        "descricao": "Gestão ativa combinando renda fixa, ações e câmbio. Busca bater o CDI.",
        "detalhe": (
            "Gestor profissional aloca dinamicamente entre classes de ativos. "
            "Taxa de administração: 1–2% a.a. + taxa de performance (20% do que exceder o CDI). "
            "Bons fundos históricos: SPX Nimitz, Verde, Kapitalo."
        ),
        "cor_grafico": "#EF9F27",
    },
    {
        "id": "cripto",
        "nome": "Criptomoedas (BTC/ETH)",
        "categoria": "Alternativo",
        "cat_cor": "#993C1D",
        "cat_fundo": "#FAECE7",
        "retorno_aa": 0.30,           # Bitcoin média geométrica ~30% a.a. (2015–2023)
        "risco": "Muito Alto",
        "risco_nivel": 4,
        "valor_minimo": "R$ 1",
        "liquidez": "Imediata",
        "perfis": ["Agressivo"],
        "descricao": "Ativos digitais descentralizados. Altíssima volatilidade e potencial especulativo.",
        "detalhe": (
            "Bitcoin valorizou em média ~30% a.a. desde 2015, mas com quedas de 70–80% "
            "(ex: -77% em 2018, -65% em 2022). Máximo recomendado: 5–10% da carteira. "
            "*Retorno histórico não garante resultado futuro."
        ),
        "cor_grafico": "#F0997B",
    },
]

CENARIOS = {
    "Base":       {"mult": 1.00, "cor": "#534AB7", "desc": "Retornos históricos médios"},
    "Otimista":   {"mult": 1.40, "cor": "#1D9E75", "desc": "Mercado favorável (+40% sobre a média)"},
    "Pessimista": {"mult": 0.55, "cor": "#D85A30", "desc": "Mercado adverso (55% da média)"},
}

RISCO_COR = {
    "Baixo":      "#1D9E75",
    "Médio":      "#185FA5",
    "Alto":       "#534AB7",
    "Muito Alto": "#993C1D",
}
