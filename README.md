# Paradigmas de Programação 2026.2 — Trabalho em dupla

**Dupla:** Leonardo Dantas Andrade de Alencar e João Victor Amorim

## Projeto analisado
- **Projeto:** Task Manager (CLI), de Sheikh-H
- **Repositório:** https://github.com/Sheikh-H/Python-ToDo-List
- **Linguagem:** Python (somente biblioteca padrão)
- **Licença:** MIT (créditos preservados em `original/LICENCE`)
- **Commit analisado:** `81c0fb8d2c9cb3c17ca41f828043f9b4b57e5f18`
- **Finalidade:** gerenciador de tarefas por terminal, com prioridade, prazo e persistência em `tasks.json`.

## Recorte
O **ajuste automático de prioridade** conforme o prazo se aproxima
(1 dia antes: +1 nível; 1 hora antes: +1 nível; máximo = High), em `task_manager.py`.

## Melhorias implementadas
Separar o **cálculo de prioridade** da leitura/gravação do `tasks.json` e da interface,
criando uma **função pura** (`melhoria/prioridade.py`) e comparando seus resultados
com os da versão original usando os mesmos casos de entrada e saída.

1. **`ajustar_prioridade` (pureza):** substitui `adjust_priority` (original, linhas 9–20).
   Recebe `agora` como parâmetro em vez de chamar `datetime.now()` e não altera a tarefa.
2. **`ordenar_por_prioridade` (imutabilidade + alta ordem):** substitui o trecho de
   `view_all_tasks` (linhas 152–154) que muta as tarefas e ordena no lugar; devolve
   uma lista nova usando `sorted(key=...)`.

| Original (`original/task_manager.py`) | Melhoria (`melhoria/prioridade.py`) |
|---|---|
| `now = datetime.now()` dentro da função | `agora` recebido como parâmetro |
| `task["priority"] = ...` (muta a tarefa) | devolve um valor novo |
| `[adjust_priority(t) for t in tasks]` + `tasks.sort(...)` | `sorted([{**t, ...}], key=...)` |
| prioridade desconhecida vira `Low` silenciosamente | prioridade inválida gera `ValueError` |

## Estrutura
```
original/   código original do autor + LICENCE (sem alterações)
melhoria/   código modificado (funções puras)
tests/      testes da melhoria e comparação com a original
demo.py     demonstração lado a lado
```

## Como verificar
```
python -m unittest discover -s tests -v
python demo.py                            # comparação lado a lado
```
`tests/test_comparacao.py` executa a `adjust_priority` **original** (extraída do arquivo sem
alterá-lo, com relógio fixo) e a versão nova com os mesmos casos, e confirma resultados iguais.
