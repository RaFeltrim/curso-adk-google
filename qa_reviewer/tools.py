"""Ferramentas próprias do revisor QA (funções puras, testáveis sem modelo)."""
import re

SEVERIDADES = ("P0", "P1", "P2")


def classificar_severidade(descricao: str) -> dict:
    """Classifica um bug por palavras-chave. Retorna severidade e motivo."""
    texto = descricao.lower()
    if re.search(r"crash|perda de dados|seguran|vazamento|não abre|nao abre|500", texto):
        return {"severidade": "P0", "motivo": "impacto crítico ou segurança"}
    if re.search(r"erro|falha|quebra|incorreto|não salva|nao salva", texto):
        return {"severidade": "P1", "motivo": "funcionalidade principal afetada"}
    return {"severidade": "P2", "motivo": "cosmético ou contornável"}


def gerar_checklist(titulo: str) -> dict:
    """Checklist mínimo de regressão para uma funcionalidade."""
    return {
        "funcionalidade": titulo,
        "itens": [
            "fluxo feliz",
            "entrada inválida",
            "estado vazio",
            "erro de rede/servidor",
            "acessibilidade básica (foco e contraste)",
            "mobile e desktop",
        ],
    }
