# Curso ADK (Google Skills) — projeto próprio

Agente revisor de QA construído a partir da trilha *Develop Agents with
Agent Development Kit (ADK)* do Google Skills. Só produção própria:
nenhum material do curso neste repositório.

## O que tem
- `qa_reviewer/tools.py` — ferramentas puras: classificação de severidade
  P0/P1/P2 e checklist de regressão.
- `qa_reviewer/agent.py` — `root_agent` ADK (quando `google-adk` está
  instalado) + modo mock offline determinístico.
- `tests/` — testes locais sem chave e sem custo.

## Rodar
```bash
python3 -m unittest discover -s tests -v   # mock, custo zero
pip install google-adk                      # opcional, p/ agente real
adk run qa_reviewer                         # exige chave Gemini própria
```

## Aprendizados
Ver `ANOTACOES.md`.
