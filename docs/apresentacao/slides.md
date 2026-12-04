# Slides — BiblioAPI

Narrativa versionada da fala. O deck clicável fica em `INTERNO/apresentacao_trabalho.html` e não entra no Git. As provas com SHA ficam em `INTERNO/apresentacao_evidencias.html`. Aula 5: 07/12/2026. Prazo de publicação: 04/12/2026 às 22h. A tag `entrega-final` marca o merge deste fechamento. Base anterior: `7ba78f4` (PR #34).

## Capa

API de biblioteca. Sócios, livros, reservas FIFO, empréstimos e recomendações. Nove rotas de negócio mais `GET /saude`. Camada única `app/service.py`.

## Ambiente

Windows e PowerShell no desenvolvimento. A API que o avaliador sobe é o container: Python 3.11, porta 8000, `Dockerfile` e `docker-compose.yml`. O certificado público do Norton entrou no PR #2 `42fb429`. Ollama 0.40.17 no host, modelo `llama3.1:8b`, timeout 15 s. O container alcança o modelo por `host.docker.internal:11434`. O CI não chama o Ollama. Hardware medido: Intel Core Ultra 7 255HX, 31,4 GB, RTX 5070 Laptop 8151 MiB.

## Arquitetura

`app/routes.py` e `mcp_server/` chamam `app/service.py`. O SQLite abre em `app/db.py`. `sqlite3` não aparece fora de `db.py` e `service.py`. Não há `repository`. `app/ollama_client.py` só entra em `POST /recomendacoes`. O filesystem externo lê `docs/` e `evals/` e não participa dessa cadeia. ADRs 0001 a 0004.

`exemplares_disponiveis` é conta, não coluna: exemplares menos reservas prontas menos empréstimos abertos. Cancelar reserva e devolver livro usam a mesma promoção de fila.

## Endpoints

| Rota | Sucesso | Regra |
| :--- | :--- | :--- |
| `GET /saude` | 200 `{"status":"ok"}` | Healthcheck |
| `POST /socios` | 201 | RN01. E-mail único. 409 se repetir. 422 se vazio |
| `POST /livros` | 201 | RN02 e RN15. Exemplares de 1 a 50. 409 se a obra já existe. 422 fora disso |
| `PATCH /livros/{id}` | 200 | RN16. Altera só a quantidade. 404, 409 se ficar abaixo do comprometido, 422 fora de 1 a 50 |
| `GET /livros` | 200 | RN10. Lista com `exemplares_disponiveis` |
| `POST /reservas` | 201 | RN03, RN04, RN08, RN09. Nasce pronta ou aguardando. 404 ou 409 |
| `DELETE /reservas/{id}` | 204 | RN05, RN06, RN07. Cancela, compacta e promove |
| `POST /emprestimos` | 201 | RN11. Consome reserva pronta. Não fura fila. 409 se já aberto |
| `POST /emprestimos/{id}/devolucao` | 200 | RN12. Marca devolvido e promove a fila. 409 se já devolvido |
| `POST /recomendacoes` | 200 | RN13 e RN14. `origem` `ollama` ou `fallback_deterministico` |

Corpo inválido é 422 do Pydantic, antes da regra. OpenAPI em `/docs`. E-mail de teste só `@biblioteca.example.com`.

`POST /recomendacoes` recebe `socio_id` e `limite` (1 a 10, padrão 3). Candidatos são livros com exemplar disponível que o sócio ainda não emprestou, aberto ou já devolvido. O histórico não vai no prompt: a exclusão é feita em código, e o modelo só vê o catálogo entre `<catalogo>` e `</catalogo>`. Id inventado, lista vazia ou Ollama indisponível caem no fallback: mais emprestado primeiro, `livro_id` crescente no empate. `motivo` do modelo é cortado em 200 caracteres e não executa ação.

## Testes

BDD em `features/` com pytest-bdd. HTTP em `tests/test_*_api.py`. Serviço, fila e concorrência em `tests/test_*_service.py`. Injection em `tests/test_prompt_injection.py`: id inventado não empresta, campo extra some, SQL no título não apaga o catálogo. Golden set 12/12 sem rede. Skill: F1 0,71 na v1 e 1,00 na v2, runner sem modelo. Guardrail em `tests/test_guardrail.py`.

Na main `df1d450` o CI conta 95 testes e 87,54% de `app` mais `mcp_server`. O piso é 70%.

## Relatório do pytest

O `pytest -q` do README fica no comando local de cinco linhas. No CI o log nomeia cada teste. O topo do job escreve total, passou, falhou e pulou. O artifact `pytest-report` traz:

- `pytest.html` — cada teste, duração e a falha
- `htmlcov/index.html` — cobertura por arquivo
- `pytest.xml` e `coverage.xml`

O GitHub não desenha o HTML na página. Baixa-se o artifact e abre-se `pytest.html`. Prova: [run 46536190628](https://github.com/magnosfranco/BiblioAPI/actions/runs/46536190628). PR #30 `657110e` publicou o resumo e o JUnit e tirou o aviso de Node 20. PR #31 `df1d450` acrescentou os dois HTML. O aviso do TestClient sobre `httpx2` continua visível.

## CI

Job `test`: Python 3.11, ruff, pytest, pip-audit. Job `gitleaks`: histórico inteiro. Checkout, setup-python e upload-artifact na v6. Gitleaks-action na v3. Essas versões declaram Node 24. Dispara em pull request e em push na main. A permissão de escrita existe para publicar o artifact.

`mcp_server/server.py` fica perto de 60% e `__main__.py` em 0%. O piso é do combinado, que passa de 87%. A rubrica ainda quer o workflow verde no SHA da tag.

## Agentes

`AGENTS.md` v3 exige plano aceito antes de editar `app/` ou `mcp_server/`. O hook `.cursor/hooks.json` chama `scripts/guardrail_check.py`. O padrão é o Estágio B.

`biblioapi-service` expõe `listar_livros`, `emprestar` e `devolver` sobre `app.service`. Stdout é o protocolo. `biblio-filesystem` só lê `docs/` e `evals/`. Listar `app/` responde Access denied. O Cursor carrega o MCP com a janela aberta em `repo/`.

A skill `auditar-biblioapi` dispara pela descrição. O eval não usa LLM.

O `spec-reviewer` comenta o PR e para. Magno responde na segunda mensagem, porque a conta do GitHub é a mesma. O `doc-architect` escreve plano e relatório e não mergeia. O handoff P1 está em `docs/a2a-handoff.md`: o arquiteto preenche o pacote e para; o revisor preenche só o veredito.

## RM1 — spec antes do código

`SPEC.md`, features e ADRs 0001–0004 no commit `c5c12e5`, sem `app/`. Merge: PR #3 `ba4e313`.

## RM2 — AGENTS.md

v1 no PR #1, v2 no PR #3, v3 no PR #19 `aca9b1f`.

## RM3 — vibe × spec

Vibe: PR #6 `5394d4e`, cerca de 5 min, 1 retrabalho. Spec+Plano: PR #10 `709adec`, cerca de 14–16 min, 2 retrabalhos. Conclusão: PR #11 `015f5db`. Mais previsível: Spec+Plano.

## RM4 — MCP

Próprio: PR #13 `dcb50d0`. Externo: PR #15 `17b5e65`. Chamada real: PR #22 `95967de`, revalidada no PR #26.

## RM5 — skill

`auditar-biblioapi`. Runner sem modelo. F1 0,71 → 1,00. PR #19.

## RM6 — guardrail

Estágio B é o padrão. PR #19. Teste em `tests/test_guardrail.py`.

## RM7 — CI

Jobs `test` e `gitleaks`. A v3 mede `app` e `mcp_server`, piso 70%, e executa o teste de injection. O relatório visual está na main desde o PR #31. A prova da entrega é o CI verde no SHA da tag `entrega-final`. O pai `7ba78f4` já está verde na run `47004779259`.

## RM8 — revisão

Comentário `spec-reviewer (RM8)` e resposta de Magno nos PRs #10, #13, #17, #20, #22, #24, #26, #28 («approved!!»), #30 («approved») e #31 («approved!»). O requisito não se encerra. Tabela: `docs/evidencias/revisao-agente-rm8.md`.

## RM9 — ameaças

`docs/threat-model.md` e `tests/test_prompt_injection.py`. PR #24 `1bc18b8`.

## RM10 — golden set

12/12 em `evals/relatorio_recomendacoes.md`. Modelo `llama3.1:8b`. PR #17 e PR #19. O `qwen3.5:4b` não foi adotado.

## RM11 — rastreio

Cadeias com plano: #10, #13, #15, #17, #22, #24, #26, #28 e, no plano 009, os PRs #30 e #31 (issue #29). O PR #19 tem issue e não tem plano. Ficou fora da amostra.

## RM12 — este relatório

`ADLC-REPORT.md` lista ferramenta e modelo por fase. Esta página é a narrativa versionada. Aula 5 em 07/12/2026. A tag `entrega-final` marca o merge deste fechamento, publicado até 04/12/2026 às 22h.

## Demo

README, cinco comandos: `docker compose build`, `docker compose run --rm api pytest -q`, `docker compose up -d api`, `curl -s http://localhost:8000/saude`, `docker compose down`. No ao vivo: o artifact `pytest-report` da run 46536190628, o guardrail negando e o relatório de eval.
