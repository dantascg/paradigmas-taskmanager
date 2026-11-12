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

## Melhoria planejada (preliminar)
Separar o **cálculo de prioridade** da leitura/gravação do `tasks.json` e da interface,
criando uma **função pura** (`melhoria/prioridade.py`) e comparando seus resultados
com os da versão original usando os mesmos casos de entrada e saída.

## Estrutura
```
original/   código original do autor (copiar task_manager.py + LICENCE aqui, sem alterar)
melhoria/   código modificado (função pura)
tests/      testes da função pura
```

## Como verificar
```
python -m unittest discover -s tests -v
```
