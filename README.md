# Library API - FastAPI + MongoDB + Docker

Uma aplicação backend CRUD para gerenciar uma biblioteca de livros, construída com FastAPI e MongoDB, utilizando Docker para containerização.

## 📋 Requisitos

- Docker
- Docker Compose

## 🏗️ Arquitetura Modular

O projeto segue uma arquitetura modular com as seguintes camadas:

```
app/
├── database.py              # Conexão com MongoDB
├── main.py                  # Aplicação FastAPI
├── requirements.txt         # Dependências
├── schemas/
│   └── book_schema.py       # Modelo de dados (Pydantic)
├── repositories/
│   └── book_repository.py   # Acesso aos dados (CRUD no BD)
├── services/
│   └── book_service.py      # Lógica de negócio
├── routers/
│   └── book_router.py       # Endpoints da API
├── Dockerfile
├── docker-compose.yaml
└── .gitignore
```

## 🚀 Como Executar

### Usando Docker Compose

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd app
```

2. Inicie os containers:
```bash
docker-compose up -d
```

3. A API estará disponível em: `http://localhost:8000`

4. Acesse a documentação Swagger: `http://localhost:8000/docs`

### Sem Docker (Desenvolvimento Local)

1. Inicie o MongoDB localmente na porta 27017

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Execute a aplicação:
```bash
python -m uvicorn main:app --reload
```

## 📚 Endpoints da API

### Livros

- **GET** `/books` - Listar todos os livros
- **POST** `/books` - Criar um novo livro
- **GET** `/books/{book_id}` - Obter um livro específico
- **PUT** `/books/{book_id}` - Atualizar um livro
- **DELETE** `/books/{book_id}` - Deletar um livro
- **GET** `/` - Status da API

## 📝 Exemplo de Uso

### Criar um livro
```bash
curl -X POST "http://localhost:8000/books" \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Clean Code",
    "autor": "Robert C. Martin",
    "ano_publicacao": 2008,
    "isbn": "978-0132350884"
  }'
```

### Listar todos os livros
```bash
curl -X GET "http://localhost:8000/books"
```

### Obter um livro específico
```bash
curl -X GET "http://localhost:8000/books/{book_id}"
```

### Atualizar um livro
```bash
curl -X PUT "http://localhost:8000/books/{book_id}" \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Clean Code - Segunda Edição",
    "autor": "Robert C. Martin",
    "ano_publicacao": 2008,
    "isbn": "978-0132350884"
  }'
```

### Deletar um livro
```bash
curl -X DELETE "http://localhost:8000/books/{book_id}"
```

## 🛑 Parar a Aplicação

```bash
docker-compose down
```

## 📊 Atributos de um Livro

- `titulo` (string) - Título do livro
- `autor` (string) - Autor do livro
- `ano_publicacao` (integer) - Ano de publicação
- `isbn` (string) - ISBN do livro

## 💾 Banco de Dados

- **Database**: `biblioteca`
- **Collection**: `books`
- **Server**: MongoDB 7

## 📄 Licença

Este projeto é fornecido como exemplo educacional.
