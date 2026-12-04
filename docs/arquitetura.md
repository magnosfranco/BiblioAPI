# Arquitetura — BiblioAPI

O contrato está no `SPEC.md` §2 e no ADR 0001. Esta página só aponta o que já está na main.

```
HTTP (routes) ──┐
                ├──► app/service.py ──► SQLite
MCP (tools)  ───┘         │
                          └── app/ollama_client.py ──► Ollama (só em /recomendacoes)
```

- Não há `repository` nem DAO.
- `sqlite3` só em `app/db.py` e `app/service.py`.
- Rotas e o MCP próprio só chamam `app.service`. O MCP não importa FastAPI e não escreve log em stdout.
- `app/ollama_client.py` é a borda HTTP do modelo. Quem decide o fallback é `app.service.recomendar`.
- O MCP externo (`biblio-filesystem`) não entra nessa cadeia. Ele só lê `docs/` e `evals/`.

## Endpoints

O contrato completo está no `SPEC.md`. Esta tabela é o mapa da fala.

| Rota | Sucesso | Quando erra |
| :--- | :--- | :--- |
| `GET /saude` | 200 `{"status":"ok"}` | — |
| `POST /socios` | 201 | 409 e-mail repetido. 422 vazio |
| `POST /livros` | 201 | 409 obra já cadastrada. 422 fora de 1–50 exemplares, ou título e autor vazios |
| `PATCH /livros/{id}` | 200, estoque novo | 404. 409 abaixo do comprometido. 422 fora de 1–50 |
| `GET /livros` | 200, com `exemplares_disponiveis` calculado | — |
| `POST /reservas` | 201 `pronta` ou `aguardando` | 404 sócio ou livro. 409 já há reserva ativa do par |
| `DELETE /reservas/{id}` | 204 | 404. 409 já encerrada |
| `POST /emprestimos` | 201 `aberto` | 404. 409 fila ou empréstimo já aberto |
| `POST /emprestimos/{id}/devolucao` | 200 `devolvido` | 404. 409 já devolvido |
| `POST /recomendacoes` | 200, `origem` `ollama` ou `fallback_deterministico` | 404 sócio |

`exemplares_disponiveis` não é coluna. É exemplares menos reservas `pronta` menos empréstimos `aberto`. Cancelar e devolver chamam a mesma promoção de fila.
