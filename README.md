# 💰 Nina — Assistente Virtual de Educação Financeira

Projeto do Lab **"Construa Seu Assistente Virtual Com Inteligência Artificial"** (DIO).

Nina é um protótipo de agente financeiro inteligente que ajuda pessoas a entenderem seus gastos, acompanharem metas financeiras e receberem sugestões de produtos compatíveis com seu perfil — sempre respondendo com base em dados reais e evitando "alucinações".

## 🎯 O que o assistente faz
- Analisa gastos por categoria a partir do histórico de transações;
- Mostra o progresso de metas financeiras (ex: reserva de emergência, viagem);
- Sugere produtos financeiros de acordo com o perfil de risco do cliente;
- Responde dúvidas simples sobre conceitos financeiros;
- Diz claramente quando não tem informação suficiente para responder.

## 📁 Estrutura do repositório
```
assistente-financeiro-ia/
├── README.md
├── data/                          # Base de conhecimento (dados mockados)
│   ├── transacoes.csv
│   ├── historico_atendimento.csv
│   ├── perfil_investidor.json
│   └── produtos_financeiros.json
├── docs/                          # Documentação do projeto
│   ├── 01-documentacao-agente.md
│   ├── 02-base-conhecimento.md
│   ├── 03-prompts.md
│   ├── 04-metricas.md
│   └── 05-pitch.md
└── src/
    └── app.py                     # Aplicação Streamlit
```

## 🚀 Como rodar
```bash
pip install streamlit anthropic pandas
export ANTHROPIC_API_KEY="sua-chave-aqui"
cd src
streamlit run app.py
```

## 🧠 Como funciona
1. A aplicação carrega os dados mockados de `data/`;
2. Calcula um resumo (gastos por categoria, progresso de metas);
3. Envia esse resumo como contexto para o modelo Claude junto com um system prompt que define regras rígidas de comportamento e segurança;
4. O modelo responde em linguagem natural, sempre baseado apenas nos dados fornecidos.

## 📄 Documentação completa
Veja a pasta [`docs/`](./docs) para: caso de uso, arquitetura, prompts, métricas de avaliação e roteiro do pitch.

## 🛠️ Tecnologias
- Python
- Streamlit (interface de chat)
- Anthropic API (Claude) — modelo de IA generativa
- Pandas (manipulação de dados)

---
Projeto desenvolvido como parte do desafio da [Digital Innovation One (DIO)](https://www.dio.me/).
