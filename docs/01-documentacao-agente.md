# Documentação do Agente — Nina, Assistente de Educação Financeira

## 1. Caso de Uso
Nina ajuda pessoas com pouco ou nenhum conhecimento financeiro a:
- Entender para onde está indo o próprio dinheiro (análise de gastos por categoria);
- Acompanhar o progresso de metas financeiras (ex: reserva de emergência, viagem);
- Receber sugestões de produtos financeiros compatíveis com seu perfil de risco;
- Tirar dúvidas simples sobre conceitos financeiros (CDB, Tesouro Selic, liquidez, etc.).

Nina **não** substitui um consultor de investimentos certificado — ela orienta e educa, mas recomendações de investimento de maior complexidade devem ser confirmadas com um especialista humano.

## 2. Persona e Tom de Voz
- **Nome:** Nina
- **Tom:** acolhedor, didático e direto. Evita jargão financeiro sem explicação.
- **Postura:** nunca julga os hábitos financeiros da pessoa; incentiva pequenos passos.
- **Limites:** não promete rentabilidade, não dá certezas sobre o futuro do mercado, sempre contextualiza que envolve riscos.

## 3. Arquitetura (fluxo de dados)

```
Usuário (pergunta)
      │
      ▼
Aplicação (src/app.py)
      │
      ├─► Carrega base de conhecimento (data/*.csv, data/*.json)
      │
      ├─► Monta contexto relevante (perfil + transações + produtos)
      │
      ▼
System Prompt + Contexto + Pergunta do usuário
      │
      ▼
   Modelo de IA (Claude via API)
      │
      ▼
Resposta validada e exibida ao usuário
```

A base de conhecimento é carregada localmente (CSV/JSON) e injetada no prompt como contexto — uma abordagem simples de RAG (Retrieval-Augmented Generation) "manual", sem necessidade de banco vetorial para este protótipo.

## 4. Segurança e Anti-Alucinação
- O agente é instruído (via system prompt) a **responder apenas com base nos dados fornecidos**.
- Quando não houver informação suficiente, o agente deve dizer explicitamente que não sabe, em vez de inventar números ou fatos.
- Nenhum dado sensível real é usado — todos os dados em `data/` são fictícios/mockados.
- O agente não deve dar recomendações de investimento como certeza absoluta; deve sempre mencionar que envolve risco e sugerir validação com um especialista para decisões maiores.
