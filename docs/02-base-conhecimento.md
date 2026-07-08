# Base de Conhecimento

## Fontes de Dados

| Arquivo | Formato | Descrição | Uso pelo agente |
|---|---|---|---|
| `transacoes.csv` | CSV | Histórico de transações (entradas e saídas) | Calcular gastos por categoria, identificar padrões |
| `historico_atendimento.csv` | CSV | Atendimentos anteriores | Dar continuidade a dúvidas já levantadas pelo cliente |
| `perfil_investidor.json` | JSON | Perfil de risco, renda e metas do cliente | Personalizar respostas e recomendações |
| `produtos_financeiros.json` | JSON | Catálogo de produtos disponíveis | Sugerir produtos compatíveis com o perfil |

## Estratégia de Recuperação de Contexto
Como o volume de dados é pequeno (protótipo), a aplicação:
1. Carrega todos os arquivos da pasta `data/` na inicialização;
2. Calcula um resumo simples (ex: total gasto por categoria no mês, progresso de cada meta);
3. Injeta esse resumo + os dados brutos relevantes como contexto no prompt enviado à IA.

Isso evita que o modelo precise "adivinhar" números — ele recebe os dados já calculados e só precisa interpretá-los e comunicá-los de forma clara.

## Evolução Futura
Para uma versão mais robusta, essa base poderia evoluir para:
- Um banco de dados relacional (Postgres) no lugar dos CSVs;
- Um banco vetorial (ex: Chroma, Pinecone) para busca semântica em uma base maior (artigos, FAQs);
- Integração com Open Finance para dados reais do cliente (mediante consentimento).
