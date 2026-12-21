# Anotações próprias — ADK

- ADK é o framework open-source (Apache-2.0) de agentes do Google,
  code-first: agente = modelo + instrução + ferramentas (+ sub-agentes).
- Ferramenta é função Python comum: assinatura e docstring viram o
  schema que o modelo enxerga. Tool pura = testável sem modelo.
- `root_agent` num pacote é a convenção para `adk run`/`adk web`.
- Sessão guarda histórico + estado da conversa; memória é entre sessões;
  artefatos são arquivos. Separar os três evita agente "esquecido".
- MCP entra como toolset (ferramentas externas), A2A para agente↔agente.
- Estratégia de custo: mock determinístico nos testes, modelo real só
  na avaliação; limitar chamadas por execução.
- Aplicação QA: severidade e checklist como tools, evidência obrigatória
  na instrução — agente não conclui sem reproduzir.
