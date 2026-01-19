# To-Do List Web Application

Aplicação web simples de gerenciamento de tarefas.

---

## Objetivo do Projeto

Construção de uma aplicação **full stack** para gerenciamento de tarefas (To-Do List).

---

## Stack

### Backend

* Python 3.11
* FastAPI
* SQLAlchemy
* SQLite
* Uvicorn

### Frontend

* React
* Vite

### Infraestrutura

* Docker
* Docker Compose

---

## Funcionalidades

* Criar tarefas
* Listar tarefas
* Atualizar tarefas (status)
* Remover tarefas
* Comunicação Frontend ↔ Backend via API REST
* Documentação automática da API (Swagger)

---

## Estrutura do Projeto

```text
app_web_to_do_list/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       └── routes/
│   │   ├── database/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── tests/
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── Dockerfile
│   ├── package.json
│   └── vite.config.js
│
├── docker-compose.yml
└── README.md
```

### Responsabilidades por pasta (Backend)

| Pasta    | Responsabilidade              |
| -------- | ----------------------------- |
| routes   | Endpoints HTTP                |
| schemas  | Validação de dados            |
| models   | Modelos de persistência       |
| services | Regras de negócio             |
| database | Engine, sessão e conexão      |
| tests    | Testes automatizados          |

---

## Como Executar o Projeto (Recomendado)

### Pré-requisitos

* Docker
* Docker Compose

### Passos

Na raiz do projeto:

```bash
docker compose up --build
```

Após o build:

* Frontend: [http://localhost:5173](http://localhost:5173)
* Backend (API): [http://localhost:8000](http://localhost:8000)
* Swagger: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## Executando sem Docker (opcional)

### Backend

```bash
py -3.11 -m venv .venv
.\.venv\Scripts\activate
pip install -r backend/requirements.txt
uvicorn app.main:app --reload
```

Acesse:

* [http://localhost:8000](http://localhost:8000)
* [http://localhost:8000/docs](http://localhost:8000/docs)

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Acesse:

* [http://localhost:5173](http://localhost:5173)

---

## Observações

* O frontend foi mantido simples, com foco em funcionalidade e integração com a API.
* O banco de dados utilizado é SQLite, criado automaticamente na inicialização.

---
