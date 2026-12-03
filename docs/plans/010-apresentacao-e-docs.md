# Plano 010 — Apresentação e documentação alinhadas à main

| Campo | Valor |
| :--- | :--- |
| Issue | [#32](https://github.com/magnosfranco/BiblioAPI/issues/32) |
| Branch sugerida | `docs/plano-010-apresentacao` |
| RMs | RM12, RM8 |

## Decisão humana

| Item | Status |
| :--- | :--- |
| Decisão humana: aceita | **aceita** |
| Aprovador | Magno da Silva Franco |
| Data | 2026-11-30 |

> A autorização foi atualizar a documentação e criar a apresentação do trabalho.

## 1. Objetivo

A narrativa versionada passa a explicar ambiente, arquitetura, endpoints, testes, o relatório HTML do pytest, o CI e o lugar de cada RM. A tabela do RM8 ganha os fios que já têm resposta.

## 2. Escopo

### Inclui

- `docs/apresentacao/slides.md`
- `docs/arquitetura.md` com o mapa das rotas
- `ADLC-REPORT.md` com o artifact do pytest
- `docs/evidencias/revisao-agente-rm8.md` com os PRs #30 e #31

### Não inclui

- A tag `entrega-final`
- Inventar a segunda mensagem do PR #28
- A apostila e os decks de `INTERNO/`

## 3. Critérios de aceite

- [x] Os slides citam a main `df1d450` e a run `46536190628`.
- [x] A tabela do RM8 inclui #30 e #31. A resposta do #28 entrou depois e foi registrada no PR #34.
- [x] PR com RM12 no assunto e comentário do spec-reviewer: [#34](https://github.com/magnosfranco/BiblioAPI/pull/34).
