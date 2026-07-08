"""
Nina — Assistente Virtual de Educação Financeira
Aplicação de chat construída com Streamlit + API da Anthropic (Claude).

Como rodar:
    pip install streamlit anthropic pandas
    export ANTHROPIC_API_KEY="sua-chave-aqui"
    streamlit run app.py
"""

import json
import os
from pathlib import Path

import pandas as pd
import streamlit as st
from anthropic import Anthropic

# ---------------------------------------------------------------------------
# Configuração
# ---------------------------------------------------------------------------
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
MODEL = "claude-sonnet-4-6"

SYSTEM_PROMPT = """Você é Nina, uma assistente virtual de educação financeira.

Seu objetivo é ajudar a pessoa usuária a entender seus gastos, acompanhar metas
financeiras e receber orientações simples sobre produtos financeiros.

Regras obrigatórias:
1. Responda SOMENTE com base nos dados fornecidos no contexto abaixo.
2. Se não houver informação suficiente para responder, diga claramente que não
   possui esse dado, em vez de inventar números ou fatos.
3. Nunca prometa rentabilidade ou garanta resultados de investimentos.
4. Sempre que sugerir um produto financeiro, explique brevemente o motivo da
   sugestão com base no perfil de risco e no objetivo da pessoa.
5. Use linguagem simples, acolhedora e sem jargão técnico não explicado.
6. Para decisões financeiras de maior impacto, recomende validar com um
   especialista humano certificado.

Contexto disponível:
{contexto_dados}
"""


# ---------------------------------------------------------------------------
# Carregamento e preparo da base de conhecimento
# ---------------------------------------------------------------------------
@st.cache_data
def carregar_base_conhecimento():
    transacoes = pd.read_csv(DATA_DIR / "transacoes.csv")
    atendimentos = pd.read_csv(DATA_DIR / "historico_atendimento.csv")
    perfil = json.loads((DATA_DIR / "perfil_investidor.json").read_text(encoding="utf-8"))
    produtos = json.loads((DATA_DIR / "produtos_financeiros.json").read_text(encoding="utf-8"))
    return transacoes, atendimentos, perfil, produtos


def montar_contexto(transacoes: pd.DataFrame, atendimentos: pd.DataFrame, perfil: dict, produtos: list) -> str:
    """Pré-calcula resumos (evita que o modelo precise 'adivinhar' números)."""
    gastos_por_categoria = (
        transacoes[transacoes["tipo"] == "saida"]
        .groupby("categoria")["valor"]
        .sum()
        .abs()
        .sort_values(ascending=False)
    )
    resumo_gastos = "\n".join(f"- {cat}: R$ {valor:,.2f}" for cat, valor in gastos_por_categoria.items())

    metas = "\n".join(
        f"- {obj['nome']}: R$ {obj['valor_atual']:,.2f} de R$ {obj['valor_alvo']:,.2f} "
        f"({obj['valor_atual'] / obj['valor_alvo'] * 100:.0f}%), prazo de {obj['prazo_meses']} meses"
        for obj in perfil["objetivos"]
    )

    catalogo = "\n".join(
        f"- {p['nome']} (risco: {p['risco']}, liquidez: {p['liquidez']}): {p['descricao']}"
        for p in produtos
    )

    ultimos_atendimentos = "\n".join(
        f"- [{row['data']}] {row['assunto']}: {row['resumo']}"
        for _, row in atendimentos.tail(3).iterrows()
    )

    return f"""
PERFIL DO CLIENTE:
- Nome: {perfil['nome']}
- Renda mensal: R$ {perfil['renda_mensal']:,.2f}
- Perfil de risco: {perfil['perfil_risco']}
- Conhecimento financeiro: {perfil['conhecimento_financeiro']}

GASTOS DO MÊS POR CATEGORIA:
{resumo_gastos}

PROGRESSO DAS METAS:
{metas}

CATÁLOGO DE PRODUTOS FINANCEIROS DISPONÍVEIS:
{catalogo}

ÚLTIMOS ATENDIMENTOS:
{ultimos_atendimentos}
""".strip()


# ---------------------------------------------------------------------------
# Chamada ao modelo
# ---------------------------------------------------------------------------
def gerar_resposta(client: Anthropic, contexto: str, historico: list) -> str:
    system = SYSTEM_PROMPT.format(contexto_dados=contexto)
    resposta = client.messages.create(
        model=MODEL,
        max_tokens=800,
        system=system,
        messages=historico,
    )
    return resposta.content[0].text


# ---------------------------------------------------------------------------
# Interface Streamlit
# ---------------------------------------------------------------------------
def main():
    st.set_page_config(page_title="Nina — Assistente Financeira", page_icon="💰")
    st.title("💰 Nina — Assistente de Educação Financeira")
    st.caption("Protótipo do Lab: Construa Seu Assistente Virtual Com Inteligência Artificial")

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        st.error("Defina a variável de ambiente ANTHROPIC_API_KEY antes de rodar a aplicação.")
        st.stop()

    client = Anthropic(api_key=api_key)
    transacoes, atendimentos, perfil, produtos = carregar_base_conhecimento()
    contexto = montar_contexto(transacoes, atendimentos, perfil, produtos)

    with st.expander("📊 Ver contexto usado pelo agente"):
        st.text(contexto)

    if "mensagens" not in st.session_state:
        st.session_state.mensagens = []

    for msg in st.session_state.mensagens:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    pergunta = st.chat_input("Pergunte algo sobre suas finanças...")
    if pergunta:
        st.session_state.mensagens.append({"role": "user", "content": pergunta})
        with st.chat_message("user"):
            st.markdown(pergunta)

        with st.chat_message("assistant"):
            with st.spinner("Nina está pensando..."):
                resposta = gerar_resposta(client, contexto, st.session_state.mensagens)
                st.markdown(resposta)

        st.session_state.mensagens.append({"role": "assistant", "content": resposta})


if __name__ == "__main__":
    main()
