# Paradigmas de Programação 2026.2: Trabalho em dupla

**Dupla:** Leonardo Dantas Andrade de Alencar e João Victor Amorim
**Professor:** Sandeison Fernandes · UNINASSAU Maceió

> **Resumo:** a função original que ajusta a prioridade das tarefas dependia do relógio
> e alterava a tarefa recebida. Nós a reescrevemos como **função pura**, que recebe o
> horário e só devolve a resposta, e fizemos a ordenação **sem alterar a lista**.
> O resultado continua o mesmo da versão original.

## Projeto analisado
- **Projeto:** Task Manager (CLI), de Sheikh-H
- **Repositório:** https://github.com/Sheikh-H/Python-ToDo-List
- **Linguagem:** Python (somente biblioteca padrão)
- **Licença:** MIT (créditos preservados em `original/LICENCE`)
- **Commit analisado:** `81c0fb8d2c9cb3c17ca41f828043f9b4b57e5f18`
- **Finalidade:** gerenciador de tarefas por terminal, com prioridade, prazo e persistência em `tasks.json`.

## Recorte
O **ajuste automático de prioridade**: a prioridade é escolhida no cadastro (Low, Med ou High)
e, ao listar as tarefas, sobe conforme o prazo se aproxima.

| Falta até o prazo | Efeito |
|---|---|
| mais de 1 dia | nada muda |
| 1 dia ou menos | sobe 1 nível |
| 1 hora ou menos | sobe mais 1 nível (máximo = High) |

## Conceitos analisados (paradigma funcional)
Os três foram identificados no código original (`original/task_manager.py`).

| # | Conceito | Onde | Situação no original |
|---|---|---|---|
| 1 | **Efeito colateral** | `adjust_priority` (linhas 9–20) | ✗ usa `datetime.now()` e altera `task["priority"]`: função impura |
| 2 | **Função de alta ordem** | `view_all_tasks` (linha 154) | ✓ `tasks.sort(key=lambda ...)`: o `sort` recebe uma função como critério |
| 3 | **Imutabilidade** | `view_all_tasks` (linha 152) | ✗ `[adjust_priority(t) for t in tasks]` faz mutação das tarefas da lista |

**Boa decisão do autor:** os mapas `priority_map` / `reverse_map` (Low/Med/High ↔ 1/2/3) com
`min(..., 3)` deixam a regra e o teto (High) explícitos, sem uma cadeia de `if/elif`.

## Melhorias implementadas
1. **Função pura: `ajustar_prioridade(prioridade_base, prazo, agora)`**
   Substitui `adjust_priority`. Recebe o `agora` como parâmetro (no uso normal, `datetime.now()`
   passado de fora; num teste, qualquer data) e apenas devolve a nova prioridade, sem alterar a tarefa.
2. **Imutabilidade: `ordenar_por_prioridade(tarefas, agora)`**
   Substitui o trecho de `view_all_tasks` (linhas 152–154). Copia cada tarefa (`{**t}`), ajusta
   as cópias e devolve uma **lista nova** com `sorted(key=lambda ...)`, mantendo a alta ordem.

| Original (`original/task_manager.py`) | Melhoria (`melhoria/prioridade.py`) |
|---|---|
| `now = datetime.now()` dentro da função | `agora` recebido como parâmetro |
| `task["priority"] = ...` (altera a tarefa) | devolve um valor novo |
| `[adjust_priority(t) for t in tasks]` + `tasks.sort(...)` | `sorted([{**t, ...}], key=...)` (lista nova) |
| prioridade desconhecida vira `Low` silenciosamente | prioridade inválida gera `ValueError` |

## Resultado
Saída resumida de `python demo.py` (prazo em 26/10/2025 às 14:00):

| Agora | Base | Original | Melhoria | Tarefa após a original |
|---|---|---|---|---|
| 20/10 14:00 (faltam 6 dias) | Low | Low | Low | Low |
| 25/10 20:00 (faltam 18 h) | Low | Med | Med | Med (alterada) |
| 26/10 13:30 (faltam 30 min) | Low | High | High | High (alterada) |

As duas versões dão a mesma prioridade nos **18 casos** comparados pelos testes
(6 horários × 3 prioridades). Só a original altera a tarefa.

**Benefícios:** a regra pode ser testada com qualquer data, sem depender do relógio;
a prioridade escolhida no cadastro não se perde; consultar a lista não altera os dados.

**Custos e limitações:** quem chama precisa informar o `agora`; prioridade inválida passa a
gerar erro; as cópias usam um pouco mais de memória; a interface original não foi alterada
(a melhoria foi demonstrada em módulo separado).

## Estrutura
```
original/   código original do autor + LICENCE (sem alterações)
melhoria/   código modificado (funções puras)
tests/      testes da melhoria e comparação com a original
demo.py     demonstração lado a lado
```

## Como executar e verificar
Requer apenas Python 3 (sem bibliotecas externas).
```
python demo.py                            # comparação lado a lado
python -m unittest discover -s tests -v   # 10 testes
```
`tests/test_comparacao.py` executa a `adjust_priority` **original** (extraída do arquivo sem
alterá-lo, com relógio fixo, pois o original chama `main_menu()` ao ser importado) e a versão
nova com os mesmos casos, e confirma resultados iguais.

## Créditos
Código original: Sheikh-H, [Python-ToDo-List](https://github.com/Sheikh-H/Python-ToDo-List), licença MIT.
