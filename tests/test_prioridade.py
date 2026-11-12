import os
import sys
import unittest
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "melhoria"))
from prioridade import ajustar_prioridade, ajustar_prioridade_texto

PRAZO = datetime(2025, 10, 26, 14, 0)


class TestAjustarPrioridade(unittest.TestCase):
    def test_longe_do_prazo_nao_muda(self):
        self.assertEqual(ajustar_prioridade("Low", PRAZO, datetime(2025, 10, 20, 14, 0)), "Low")

    def test_um_dia_antes_sobe_um_nivel(self):
        self.assertEqual(ajustar_prioridade("Low", PRAZO, datetime(2025, 10, 25, 14, 0)), "Med")

    def test_uma_hora_antes_sobe_dois_niveis(self):
        self.assertEqual(ajustar_prioridade("Low", PRAZO, datetime(2025, 10, 26, 13, 0)), "High")

    def test_limite_maximo_high(self):
        self.assertEqual(ajustar_prioridade("High", PRAZO, datetime(2025, 10, 26, 13, 30)), "High")

    def test_prazo_vencido_vira_high(self):
        self.assertEqual(ajustar_prioridade("Med", PRAZO, datetime(2025, 10, 27, 9, 0)), "High")

    def test_nao_depende_de_estado_externo(self):
        a = ajustar_prioridade("Low", PRAZO, datetime(2025, 10, 25, 20, 0))
        b = ajustar_prioridade("Low", PRAZO, datetime(2025, 10, 25, 20, 0))
        self.assertEqual(a, b)

    def test_formato_do_json(self):
        self.assertEqual(
            ajustar_prioridade_texto("Low", "26-10-2025 14:00", datetime(2025, 10, 25, 14, 0)), "Med"
        )


if __name__ == "__main__":
    unittest.main()
