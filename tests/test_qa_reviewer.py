import unittest

from qa_reviewer import revisar_mock
from qa_reviewer.tools import classificar_severidade, gerar_checklist


class TestRevisorQA(unittest.TestCase):
    def test_p0_seguranca(self):
        self.assertEqual(classificar_severidade("vazamento de dados no login")["severidade"], "P0")

    def test_p1_funcional(self):
        self.assertEqual(classificar_severidade("erro ao salvar formulário")["severidade"], "P1")

    def test_p2_cosmetico(self):
        self.assertEqual(classificar_severidade("botão desalinhado")["severidade"], "P2")

    def test_checklist(self):
        c = gerar_checklist("login")
        self.assertEqual(c["funcionalidade"], "login")
        self.assertIn("fluxo feliz", c["itens"])

    def test_mock_completo(self):
        r = revisar_mock("crash ao abrir tela", "home")
        self.assertEqual(r["severidade"], "P0")
        self.assertTrue(r["evidencia_necessaria"])


if __name__ == "__main__":
    unittest.main()
