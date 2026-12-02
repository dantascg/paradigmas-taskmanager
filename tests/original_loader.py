"""Carrega SOMENTE adjust_priority do arquivo original, sem alterá-lo.

O task_manager.py chama main_menu() no fim do módulo (sem
`if __name__ == "__main__"`), então um import comum abriria o menu.
Por isso extraímos a função com ast e injetamos um relógio fixo.
"""
import ast
import os
from datetime import datetime, timedelta

ORIGINAL = os.path.join(os.path.dirname(__file__), "..", "original", "task_manager.py")


def carregar_adjust_priority(agora_fixo):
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
