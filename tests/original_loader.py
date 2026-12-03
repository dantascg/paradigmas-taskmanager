"""Extrai adjust_priority do arquivo original para os testes.

O task_manager.py chama main_menu() solto no fim do módulo, então um import comum abriria o menu. Extraímos a função com ast para testar somente essa parte e usamos um relógio fixo para obter resultados reproduzíveis.
"""
import ast
import os
from datetime import datetime, timedelta

ORIGINAL = os.path.join(os.path.dirname(__file__), "..", "original", "task_manager.py")


def carregar_adjust_priority(agora_fixo):
    """Devolve adjust_priority do original com o relógio fixado."""
    arvore = ast.parse(open(ORIGINAL, encoding="utf-8").read())
    func = next(n for n in arvore.body
                if isinstance(n, ast.FunctionDef) and n.name == "adjust_priority")
    modulo = ast.Module(body=[func], type_ignores=[])

    class RelogioFixo(datetime):
        @classmethod
        def now(cls, tz=None):
            return agora_fixo

    ns = {"datetime": RelogioFixo, "timedelta": timedelta}
    exec(compile(modulo, ORIGINAL, "exec"), ns)
    return ns["adjust_priority"]
