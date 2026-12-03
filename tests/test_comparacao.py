"""Compara ORIGINAL x MELHORIA usando os mesmos casos."""
import copy
import os
import sys
import unittest
from datetime import datetime

AQUI = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(AQUI, "..", "melhoria"))
sys.path.insert(0, AQUI)
from prioridade import ajustar_prioridade_texto, ordenar_por_prioridade
from original_loader import carregar_adjust_priority

PRAZO = "26-10-2025 14:00"
AGORAS = [
    datetime(2025, 10, 20, 14, 0),   # longe do prazo
    datetime(2025, 10, 25, 14, 0),   # exatamente 1 dia antes
    datetime(2025, 10, 25, 20, 0),   # menos de 1 dia
    datetime(2025, 10, 26, 13, 0),   # exatamente 1 hora antes
    datetime(2025, 10, 26, 13, 30),  # menos de 1 hora
    datetime(2025, 10, 27, 9, 0),    # prazo vencido
]


class TestOriginalVsMelhoria(unittest.TestCase):
    def test_mesmos_resultados(self):
        """Testa que ORIGINAL e MELHORIA devolvem os mesmos resultados."""
        for agora in AGORAS:
            original = carregar_adjust_priority(agora)
            for base in ["Low", "Med", "High"]:
                with self.subTest(agora=agora, base=base):
                    t = {"priority": base, "due_date": PRAZO}
                    esperado = original(t)["priority"]
                    self.assertEqual(ajustar_prioridade_texto(base, PRAZO, agora), esperado)

    def test_original_altera_a_tarefa(self):
        """Testa que ORIGINAL altera a tarefa recebida."""
        original = carregar_adjust_priority(datetime(2025, 10, 26, 13, 0))
        t = {"priority": "Low", "due_date": PRAZO}
        original(t)
        self.assertEqual(t["priority"], "High")  # mostra o efeito colateral da ORIGINAL

    def test_melhoria_nao_altera_a_lista(self):
        """Testa que MELHORIA preserva a lista original ao ordenar."""
        tarefas = [
            {"id": 1, "priority": "Low", "due_date": PRAZO},
            {"id": 2, "priority": "Med", "due_date": "30-10-2025 10:00"},
            {"id": 3, "priority": "High", "due_date": "01-11-2025 10:00"},
        ]
        antes = copy.deepcopy(tarefas)
        nova = ordenar_por_prioridade(tarefas, datetime(2025, 10, 26, 13, 0))
        self.assertEqual(tarefas, antes)
        self.assertEqual([t["id"] for t in nova], [1, 3, 2])
        self.assertEqual(nova[0]["priority"], "High")


if __name__ == "__main__":
    unittest.main()
