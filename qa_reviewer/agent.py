"""Agente revisor QA no padrão ADK.

Com google-adk instalado e chave Gemini do próprio usuário no ambiente,
expõe `root_agent` para `adk run`/`adk web`. Sem ADK/chave, o modo mock
local (`revisar_mock`) roda offline, custo zero — é o que os testes usam.
"""
from .tools import classificar_severidade, gerar_checklist

INSTRUCAO = (
    "Você é um revisor de QA. Classifique severidade de bugs (P0/P1/P2), "
    "gere checklists de regressão e peça evidência antes de concluir."
)


def revisar_mock(descricao_bug: str, funcionalidade: str) -> dict:
    """Revisão determinística sem modelo: mesma lógica das tools do agente."""
    return {
        "bug": descricao_bug,
        **classificar_severidade(descricao_bug),
        "checklist": gerar_checklist(funcionalidade),
        "evidencia_necessaria": ["passos para reproduzir", "esperado x obtido", "ambiente"],
    }


try:  # ADK é opcional para rodar/testar local
    from google.adk.agents import Agent

    root_agent = Agent(
        name="revisor_qa",
        model="gemini-2.5-flash",
        description="Revisa bugs e gera checklists de QA.",
        instruction=INSTRUCAO,
        tools=[classificar_severidade, gerar_checklist],
    )
except ImportError:  # sem google-adk: só mock
    root_agent = None
