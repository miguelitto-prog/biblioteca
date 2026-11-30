# Biblioteca — API REST

**Nome:** Miguel Rocha
**Matrícula:** [SUA MATRÍCULA]

**GitHub:** https://github.com/miguelitto-prog/biblioteca
**Docker Hub:** https://hub.docker.com/r/SEU_USUARIO/biblioteca-web

## Como rodar o projeto

```bash
git clone https://github.com/miguelitto-prog/biblioteca.git
cd biblioteca
cp .env.example .env
```

Abra o `.env` e troque a `DJANGO_SECRET_KEY` e a `POSTGRES_PASSWORD`.

```bash
docker compose up --build
```

A API estará disponível em: http://localhost:8000/api/

## Rotas disponíveis

- GET/POST http://localhost:8000/api/livros/
- GET/PUT/PATCH/DELETE http://localhost:8000/api/livros/<id>/
- GET/POST http://localhost:8000/api/leitores/
- GET/PUT/PATCH/DELETE http://localhost:8000/api/leitores/<id>/
- GET/POST http://localhost:8000/api/emprestimos/
- GET/PUT/PATCH/DELETE http://localhost:8000/api/emprestimos/<id>/
- GET http://localhost:8000/api/emprestimos/ativos/

## Docker Hub

```bash
docker pull SEU_USUARIO/biblioteca-web:v1
```
