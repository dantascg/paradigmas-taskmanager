"""Ajusta prioridades sem efeitos colaterais.

Conceitos usados:
- pureza: recebe os dados e devolve o resultado sem ler arquivos ou usar o relógio do sistema.
- imutabilidade: não altera as tarefas nem os dicionários recebidos.
- alta ordem/lambda: usa uma função de chave para ordenar as tarefas.

Regras:
- 1 dia antes do prazo -> sobe 1 nível.
- 1 hora antes do prazo -> sobe mais 1 nível (máximo = High).
"""
from datetime import datetime, timedelta

NIVEIS = ["Low", "Med", "High"]
FORMATO_DATA = "%d-%m-%Y %H:%M"


def ajustar_prioridade(prioridade_base, prazo, agora):
    """Devolve a prioridade efetiva a partir da base, do prazo e do instante atual."""
    nivel = NIVEIS.index(prioridade_base)
    restante = prazo - agora
    if restante <= timedelta(days=1):
        nivel += 1
    if restante <= timedelta(hours=1):
        nivel += 1
    return NIVEIS[min(nivel, len(NIVEIS) - 1)]


def ajustar_prioridade_texto(prioridade_base, prazo_texto, agora):
    """Devolve a prioridade efetiva para uma data no formato do tasks.json."""
    return ajustar_prioridade(
        prioridade_base, datetime.strptime(prazo_texto, FORMATO_DATA), agora
    )


def ordenar_por_prioridade(tarefas, agora):
    """Devolve uma nova lista ordenada por prioridade efetiva e prazo."""
    def efetiva(t):
        return ajustar_prioridade_texto(t["priority"], t["due_date"], agora)

    ajustadas = [{**t, "priority": efetiva(t)} for t in tarefas]
    return sorted(
        ajustadas,
        key=lambda t: (-NIVEIS.index(t["priority"]),
                       datetime.strptime(t["due_date"], FORMATO_DATA)),
    )
