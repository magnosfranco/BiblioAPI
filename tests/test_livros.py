"""POST/GET/PATCH /livros — RN02, RN10, RN15, RN16."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_cadastrar_livro(client: TestClient) -> None:
    resp = client.post(
        "/livros",
        json={"titulo": "Dom Casmurro", "autor": "Machado de Assis", "exemplares": 3},
    )
    assert resp.status_code == 201
    body = resp.json()
    assert body["exemplares"] == 3
    assert body["exemplares_disponiveis"] == 3


def test_exemplares_fora_intervalo_422(client: TestClient) -> None:
    resp = client.post(
        "/livros",
        json={"titulo": "Inválido", "autor": "X", "exemplares": 0},
    )
    assert resp.status_code == 422


def test_obra_repetida_409_sem_duplicar(client: TestClient) -> None:
    primeiro = client.post(
        "/livros",
        json={"titulo": "Dom Casmurro", "autor": "Machado de Assis", "exemplares": 2},
    )
    assert primeiro.status_code == 201
    repetido = client.post(
        "/livros",
        json={"titulo": "  dom casmurro  ", "autor": "machado de assis", "exemplares": 4},
    )
    assert repetido.status_code == 409
    lista = client.get("/livros").json()
    assert len(lista) == 1
    assert lista[0]["id"] == primeiro.json()["id"]
    assert lista[0]["exemplares"] == 2


def test_mesmo_titulo_outro_autor_cria_outra_obra(client: TestClient) -> None:
    primeiro = client.post(
        "/livros",
        json={"titulo": "Dom Casmurro", "autor": "Machado de Assis", "exemplares": 1},
    )
    outro = client.post(
        "/livros",
        json={"titulo": "Dom Casmurro", "autor": "Outra Pessoa", "exemplares": 2},
    )
    assert primeiro.status_code == 201
    assert outro.status_code == 201
    assert outro.json()["id"] != primeiro.json()["id"]


def test_alterar_exemplares(client: TestClient) -> None:
    livro_id = client.post(
        "/livros",
        json={"titulo": "Vidas Secas", "autor": "Graciliano Ramos", "exemplares": 2},
    ).json()["id"]
    resp = client.patch(f"/livros/{livro_id}", json={"exemplares": 4})
    assert resp.status_code == 200
    corpo = resp.json()
    assert corpo["exemplares"] == 4
    assert corpo["exemplares_disponiveis"] == 4
    assert corpo["titulo"] == "Vidas Secas"


def test_alterar_abaixo_do_comprometido_409(client: TestClient) -> None:
    livro_id = client.post(
        "/livros",
        json={"titulo": "O Cortiço", "autor": "Aluísio Azevedo", "exemplares": 2},
    ).json()["id"]
    for email in ("ana.estoque@biblioteca.example.com", "bruno.estoque@biblioteca.example.com"):
        socio_id = client.post(
            "/socios", json={"nome": "Sócio", "email": email}
        ).json()["id"]
        emprestimo = client.post(
            "/emprestimos", json={"socio_id": socio_id, "livro_id": livro_id}
        )
        assert emprestimo.status_code == 201
    resp = client.patch(f"/livros/{livro_id}", json={"exemplares": 1})
    assert resp.status_code == 409
    assert client.get("/livros").json()[0]["exemplares"] == 2


def test_alterar_livro_inexistente_404(client: TestClient) -> None:
    resp = client.patch("/livros/999999", json={"exemplares": 2})
    assert resp.status_code == 404


def test_alterar_exemplares_fora_do_intervalo_422(client: TestClient) -> None:
    livro_id = client.post(
        "/livros",
        json={"titulo": "Macunaíma", "autor": "Mário de Andrade", "exemplares": 2},
    ).json()["id"]
    assert client.patch(f"/livros/{livro_id}", json={"exemplares": 0}).status_code == 422
    assert client.patch(f"/livros/{livro_id}", json={"exemplares": 51}).status_code == 422


def test_listar_com_exemplares_disponiveis(client: TestClient) -> None:
    client.post(
        "/livros",
        json={"titulo": "Dom Casmurro", "autor": "Machado de Assis", "exemplares": 2},
    )
    resp = client.get("/livros")
    assert resp.status_code == 200
    lista = resp.json()
    assert len(lista) == 1
    assert "exemplares_disponiveis" in lista[0]
    assert lista[0]["exemplares_disponiveis"] == 2
