# Plano 011 — Obra única e alteração de estoque

| Campo | Valor |
| :--- | :--- |
| Issue | [#36](https://github.com/magnosfranco/BiblioAPI/issues/36) |
| Branch sugerida | `feat/plano-011-obra-unica` |
| SPEC | `SPEC.md` · RN15, RN16 |
| ADR | 0001 (a regra nova continua em `app/service.py`) |

## Decisão humana

| Item | Status |
| :--- | :--- |
| Decisão humana: aceita | **aceita** |
| Aprovador | Magno da Silva Franco |
| Data | 2026-12-04 |

> Não há linhas `pendente` neste plano. A aceitação está na conversa de 2026-12-04: planejar e fazer a alteração no rito, atualizar o cliente de testes e só então validar, mergear e criar a tag `entrega-final`.

## 1. Objetivo

Impedir o segundo cadastro da mesma obra e permitir mudar a quantidade no registro que já existe.

## 2. Regra

Obra é título + autor, com trim e sem diferença de maiúsculas. A quantidade não identifica a obra.

| Operação | Efeito |
| :--- | :--- |
| `POST /livros` de obra nova | `201`, como hoje |
| `POST /livros` de obra já existente | `409`, sem gravar |
| `PATCH /livros/{id}` | altera só `exemplares` |
| id inexistente | `404` |
| `exemplares` fora de 1..50 | `422` |
| nova quantidade menor que reservas `pronta` + empréstimos `aberto` | `409` |

Título e autor não mudam. Não há exclusão de livro nem tool MCP nova. O MCP que lista e empresta continua na mesma camada; o `POST` repetido já falha no serviço.

## 3. Escopo

### Inclui

- RN15 e RN16 no `SPEC.md`, cenários em `features/livros.feature`
- Índice único em `livros (lower(trim(titulo)), lower(trim(autor)))`
- `AGENTS.md`, `docs/PRD.md`, `docs/arquitetura.md` e `docs/apresentacao/slides.md`: 9 endpoints de negócio + `GET /saude`
- Testes HTTP em `tests/test_livros.py` (a fatia de livros segue pytest, sem pytest-bdd)
- Cliente fora do Git (`repo_app_cli`): alterar estoque e repetir ao vivo a prova já versionada em `tests/test_prompt_injection.py` (`'; DROP TABLE livros; --` fica texto; o catálogo continua)

### Não inclui

- Somar quantidade num segundo `POST`
- Mudar título ou autor
- Apagar duplicatas antigas por SQL
- Tag `entrega-final` neste plano. A tag sai no merge seguinte, depois do CI verde e da resposta no PR

## 4. Base local já duplicada

O índice único não sobe se o SQLite já tem a mesma obra duas vezes. O volume de ensaio de 2026-12-03 e 04 está nesse estado. A validação ao vivo usa um arquivo novo, não aquele volume.
