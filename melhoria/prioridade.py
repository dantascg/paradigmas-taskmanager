"""Função pura de ajuste de prioridade (melhoria sobre o Task Manager de Sheikh-H, MIT).

Regra descrita no README do projeto original:
  - 1 dia antes do prazo: prioridade sobe 1 nível
  - 1 hora antes do prazo: sobe mais 1 nível (máximo = High)

Pura = não lê arquivo, não imprime, não usa datetime.now() e não altera os argumentos.
"""
from datetime import datetime, timedelta

NIVEIS = ["Low", "Med", "High"]
FORMATO_DATA = "%d-%m-%Y %H:%M"


def ajustar_prioridade(prioridade_base, prazo, agora):
    """Devolve a prioridade efetiva dado a base, o prazo e o instante atual."""
    nivel = NIVEIS.index(prioridade_base)
    restante = prazo - agora
    if restante <= timedelta(days=1):
        nivel += 1
    if restante <= timedelta(hours=1):
        nivel += 1
    return NIVEIS[min(nivel, len(NIVEIS) - 1)]


def ajustar_prioridade_texto(prioridade_base, prazo_texto, agora):
    """Versão para o formato do tasks.json ('26-10-2025 14:00')."""
    return ajustar_prioridade(
        prioridade_base, datetime.strptime(prazo_texto, FORMATO_DATA), agora
    )


def ordenar_por_prioridade(tarefas, agora):
    """Devolve uma NOVA lista ordenada (prioridade efetiva desc., prazo asc.).

    Não altera a lista nem os dicionários recebidos (imutabilidade);
    usa sorted() com função de chave (alta ordem).
    """
    def efetiva(t):
        return ajustar_prioridade_texto(t["priority"], t["due_date"], agora)

    ajustadas = [{**t, "priority": efetiva(t)} for t in tarefas]
    return sorted(
        ajustadas,
        key=lambda t: (-NIVEIS.index(t["priority"]),
                       datetime.strptime(t["due_date"], FORMATO_DATA)),
    )
