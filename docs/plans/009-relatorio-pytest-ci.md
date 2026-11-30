# Plano 009 — Relatório do pytest no CI

| Campo | Valor |
| :--- | :--- |
| Issue | [#29](https://github.com/magnosfranco/BiblioAPI/issues/29) |
| Branch sugerida | `ci/plano-009-relatorio-pytest` |
| RMs | RM7 |

## Decisão humana

| Item | Status |
| :--- | :--- |
| Decisão humana: aceita | **aceita** |
| Aprovador | Magno da Silva Franco |
| Data | 2026-11-30 |

> A autorização foi exibir o relatório do pytest e melhorar o que o log do CI já mostrou.

## 1. Objetivo

O passo do pytest deixa de ser só uma linha de pontos. A execução lista cada teste, guarda o JUnit e escreve o resumo na página do GitHub Actions. As actions que ainda declaram Node 20 passam para a versão em Node 24.

## 2. Escopo

### Inclui

- `pytest` no CI com `-v`, `--tb=short` e `--junitxml`, sem o `-q` do `pytest.ini`.
- `scripts/resumo_pytest_ci.py` grava o resumo em `GITHUB_STEP_SUMMARY`.
- Artifact `pytest-report` com o XML, `pytest.html` e `htmlcov/index.html`.
- `actions/checkout@v6`, `actions/setup-python@v6`, `actions/upload-artifact@v6` e `gitleaks/gitleaks-action@v3`.

### Não inclui

- Mudar o piso de 70% nem o conjunto de testes.
- Instalar `httpx2`. O aviso do `TestClient` continua visível.
- Tag `entrega-final`.

## 3. Critérios de aceite

- [x] O log do CI nomeia os testes e o resumo da execução lista passou, falhou e pulou.
- [x] O XML do pytest fica como artifact, junto com o HTML de cada teste e o HTML da cobertura.
- [x] Nenhuma action do workflow declara Node 20.
- [ ] PR com RM7 no assunto e comentário do spec-reviewer.
