# Simulador de Carteira de Investimentos

Ferramenta educacional interativa para ensinar montagem de carteira de investimentos —
construída em Python/Streamlit, com o código organizado em módulos por responsabilidade.

---

## Como rodar (3 passos)

### 1. Criar ambiente virtual e instalar dependências

Abra o terminal na pasta do projeto:

```bash
# Criar ambiente virtual
python -m venv .venv

# Ativar (Windows)
.venv\Scripts\activate

# Ativar (Mac/Linux)
source .venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

### 2. Rodar a aplicação

```bash
streamlit run app.py
```

O navegador abre automaticamente em **http://localhost:8501**

---

## Estrutura do projeto

```
carteira-investimentos/
├── app.py            ← ponto de entrada: configura a página, injeta CSS,
│                        inicializa o estado da sessão e roteia entre etapas
├── constants.py       ← constantes visuais compartilhadas (cor de texto)
├── data.py             ← dados estáticos: perguntas do quiz, perfis, ativos,
│                          cenários e cores de risco
├── finance.py          ← lógica de cálculo pura (sem streamlit): perfil,
│                          retorno ponderado, projeção, risco, formatação
├── charts.py            ← construção dos gráficos Plotly
├── styles.py             ← CSS global da aplicação
├── sidebar.py             ← navegação lateral (etapas concluídas viram
│                            botões clicáveis; futuras ficam bloqueadas)
├── views/                  ← uma view por etapa do fluxo
│   ├── inicio.py
│   ├── quiz.py
│   ├── perfil.py
│   ├── ativos.py
│   ├── alocacao.py
│   └── projecao.py
├── requirements.txt
└── README.md
```

**Por que separar assim:**
- `data.py` concentra tudo que um professor pode querer editar (retornos
  históricos, perguntas do quiz, novos ativos) sem precisar mexer em lógica
  ou em HTML/CSS.
- `finance.py` não depende do Streamlit — pode ser testado isoladamente
  (ex.: com `pytest`) ou reaproveitado em outro contexto.
- `views/` isola a interface de cada etapa, então uma mudança visual numa
  etapa não gera diffs em outras no controle de versão.
- A pasta se chama `views/`, e não `pages/`, de propósito: o Streamlit trata
  qualquer pasta `pages/` na raiz do projeto como um app multipage nativo
  (com navegação automática na sidebar), o que conflitaria com o roteamento
  manual feito aqui via `st.session_state.etapa`.

---

## Fluxo da ferramenta

```
Início → Quiz (5 perguntas) → Perfil → Seleção de Ativos
       → Alocação (sliders) → Projeção (3 cenários)
```

| Etapa | Módulo | O que acontece |
|-------|--------|-----------------|
| **Início** | `views/inicio.py` | Explica o fluxo em 4 passos |
| **Quiz** | `views/quiz.py` | 5 perguntas de perfil. Pontuação de 5 a 20 define: Conservador, Moderado, Arrojado ou Agressivo |
| **Perfil** | `views/perfil.py` | Exibe o perfil com descrição, alocação típica e resumo das respostas |
| **Ativos** | `views/ativos.py` | Grid com os ativos adequados ao perfil (retornos históricos hardcoded) |
| **Alocação** | `views/alocacao.py` | Sliders para distribuir 100% entre os ativos. Gráfico de rosca ao vivo |
| **Projeção** | `views/projecao.py` | Valor inicial + aporte mensal + horizonte. Gráficos em 3 cenários, tabela, sensibilidade, calculadora de meta e comparador de carteiras |

---

## Dependências

| Biblioteca | Uso |
|---|---|
| `streamlit` | Interface web |
| `plotly` | Gráficos interativos |
| `pandas` | Tabelas de projeção |

A aplicação é **100% autossuficiente** — todos os dados, lógica e visual estão
no próprio projeto. Não usa nenhuma API externa nem biblioteca de mercado
financeiro.

---

## Deploy no Streamlit Community Cloud

1. Suba a pasta inteira (com a estrutura acima) para um repositório no GitHub.
2. Em [share.streamlit.io](https://share.streamlit.io), aponte para o repositório
   e informe `app.py` como arquivo principal.
3. O `requirements.txt` na raiz é detectado automaticamente.

---

## Aviso

Ferramenta **educacional**. Os retornos são médias históricas e não
constituem recomendação de investimento.
