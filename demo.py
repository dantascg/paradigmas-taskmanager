"""Demonstra ORIGINAL x MELHORIA lado a lado.

A tabela mostra as prioridades de cada versão e a tarefa após ORIGINAL. A ordenação mostra a nova lista produzida por MELHORIA e confirma que a lista original continua intacta.
"""
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "melhoria"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "tests"))
from prioridade import ajustar_prioridade_texto, ordenar_por_prioridade
from original_loader import carregar_adjust_priority

PRAZO = "26-10-2025 14:00"
print(f"Prazo da tarefa: {PRAZO}\n")
print(f"{'agora':<18}{'base':<6}{'original':<10}{'melhoria':<10}{'tarefa após original'}")
for agora in [datetime(2025, 10, 20, 14), datetime(2025, 10, 25, 20), datetime(2025, 10, 26, 13, 30)]:
    for base in ["Low", "Med"]:
        tarefa = {"priority": base, "due_date": PRAZO}
        orig = carregar_adjust_priority(agora)(tarefa)["priority"]
        nova = ajustar_prioridade_texto(base, PRAZO, agora)
        print(f"{agora:%d-%m %H:%M}{'':<7}{base:<6}{orig:<10}{nova:<10}{tarefa}")

print("\nOrdenação pura (a lista original continua intacta):")
tarefas = [
    {"id": 1, "title": "Pagar conta de luz", "priority": "Low", "due_date": PRAZO},
    {"id": 2, "title": "Lavar roupa", "priority": "Med", "due_date": "30-10-2025 10:00"},
    {"id": 3, "title": "Estudar para a prova", "priority": "High", "due_date": "01-11-2025 10:00"},
]
for t in ordenar_por_prioridade(tarefas, datetime(2025, 10, 26, 13, 0)):
    print(f"  #{t['id']} {t['title']:<22} {t['priority']:<5} {t['due_date']}")
print("Lista original:", [t["priority"] for t in tarefas])
