# language: pt
Funcionalidade: Catálogo de livros
  Como atendente
  Quero cadastrar e listar livros
  Para controlar exemplares disponíveis

  Cenário: Cadastrar livro com exemplares válidos
    Quando cadastrar o livro "Dom Casmurro" do autor "Machado de Assis" com 3 exemplares
    Então a resposta deve ter status 201
    E o livro deve ter 3 exemplares

  Cenário: Rejeitar exemplares fora do intervalo 1..50
    Quando cadastrar o livro "Inválido" do autor "X" com 0 exemplares
    Então a resposta deve ter status 422

  Cenário: Rejeitar a mesma obra uma segunda vez
    Dado que existe livro "Dom Casmurro" de "Machado de Assis" com 2 exemplares
    Quando cadastrar o livro "  dom casmurro  " do autor "machado de assis" com 4 exemplares
    Então a resposta deve ter status 409
    E a listagem continua com um único "Dom Casmurro"

  Cenário: Alterar a quantidade de uma obra existente
    Dado que existe livro "Vidas Secas" de "Graciliano Ramos" com 2 exemplares
    Quando alterar o livro para 4 exemplares
    Então a resposta deve ter status 200
    E o livro deve ter 4 exemplares

  Cenário: Recusar quantidade abaixo do estoque comprometido
    Dado que o livro tem 2 exemplares e 2 empréstimos abertos
    Quando alterar o livro para 1 exemplar
    Então a resposta deve ter status 409

  Cenário: Listar livros com exemplares_disponiveis derivados
    Dado que existe livro "Dom Casmurro" com 2 exemplares
    Quando listar os livros
    Então a resposta deve ter status 200
    E cada livro listado deve incluir exemplares_disponiveis
