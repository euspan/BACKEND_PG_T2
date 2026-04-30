# Gerenciador de Tarefas API - FastAPI & PostgreSQL

Este projeto é uma API RESTful para gerenciamento de tarefas, desenvolvida com **FastAPI**, **SQLAlchemy** e **PostgreSQL**. Ele inclui um CRUD completo, suporte a migrações com **Alembic** e conteinerização com **Docker**.

## 🚀 Tecnologias Utilizadas

- **Python 3.12+**
- **FastAPI**: Framework web moderno e rápido.
- **SQLAlchemy**: ORM para interação com o banco de dados.
- **PostgreSQL**: Banco de dados relacional.
- **Docker & Docker Compose**: Para ambiente de banco de dados isolado.
- **Pydantic v2**: Validação de dados e esquemas.
- **Alembic**: Gerenciamento de migrações de banco de dados.

## 📁 Estrutura de Arquivos

- `main.py`: Ponto de entrada da aplicação com todos os endpoints CRUD.
- `models.py`: Definição das tabelas do banco de dados (ORM).
- `schemas.py`: Modelos Pydantic para validação de entrada e saída.
- `database.py`: Configuração da conexão e sessão do banco de dados.
- `test_api.py`: Script de teste automatizado para validar o CRUD.
- `docker-compose.yml`: Configuração do container PostgreSQL.
- `.env`: Variáveis de ambiente (URL do banco).
- `requirements.txt`: Dependências do projeto.

## 🛠️ Como Executar

### 1. Configurar o Banco de Dados
Certifique-se de ter o Docker instalado e execute:
```powershell
docker-compose up -d
```

### 2. Instalar Dependências
```powershell
pip install -r requirements.txt
```

### 3. Iniciar o Servidor
```powershell
python -m uvicorn main:app --reload
```
A API estará disponível em `http://127.0.0.1:8000`.

## 📑 Documentação da API

Acesse a documentação interativa (Swagger UI) em:
- [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## 🧪 Testes

Para validar se todas as operações CRUD estão funcionando corretamente, execute o script de teste (com o servidor e banco rodando):
```powershell
python test_api.py
```

## 🛣️ Endpoints Principais

- `GET /`: Mensagem de boas-vindas.
- `POST /tarefas/`: Cria uma nova tarefa.
- `GET /tarefas/`: Lista todas as tarefas.
- `GET /tarefas/{id}`: Detalhes de uma tarefa específica.
- `PUT /tarefas/{id}`: Atualiza uma tarefa existente.
- `DELETE /tarefas/{id}`: Remove uma tarefa.
