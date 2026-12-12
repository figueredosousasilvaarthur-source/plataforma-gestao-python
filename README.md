
# Plataforma de Gestão Python

Projeto desenvolvido em Python para reunir diferentes sistemas de gerenciamento em uma única aplicação.

## Funcionalidades

### Sistema bancário
- Criar contas.
- Consultar saldo.
- Realizar depósitos.
- Realizar saques.
- Consultar histórico de movimentações.
- Listar contas.

### Gerador de nomes
- Gerar nomes aleatórios.
- Gerar vários nomes.
- Adicionar nomes.
- Adicionar sobrenomes.

### Sistema de veículos
- Cadastrar veículos.
- Listar veículos.
- Pesquisar veículos.
- Remover veículos.

### Gerenciador de tarefas
- Criar tarefas.
- Listar tarefas.
- Concluir tarefas.
- Remover tarefas.

### API
- Consultar a API.
- Gerar nomes.
- Cadastrar e listar veículos.
- Remover veículos.
- Criar, listar, concluir e remover tarefas.

## Tecnologias utilizadas

- Python
- SQLite
- FastAPI
- Uvicorn
- Pydantic
- Unittest
- Git e GitHub

## Estrutura do projeto

```text
plataforma-gestao-python/
├── api/
├── banco/
├── banco_de_dados/
├── nomes/
├── tarefas/
├── testes/
├── veiculos/
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Requisitos

Python 3.10 ou superior.

## Instalação

Crie o ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual no Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Executar a plataforma

```bash
python main.py
```

O banco SQLite será criado automaticamente em:

```text
banco_de_dados/plataforma.db
```

## Executar a API

```bash
uvicorn api.rotas:app --reload
```

Acesse:

- API: http://127.0.0.1:8000
- Documentação: http://127.0.0.1:8000/docs

## Executar os testes

```bash
python -m unittest discover -s testes -p "test_*.py" -v
```

Os testes utilizam bancos de dados temporários.

## Banco de dados

A aplicação utiliza SQLite para armazenar:

- Contas bancárias.
- Movimentações financeiras.
- Veículos.
- Tarefas.

## Objetivo

Projeto de aprendizagem e portfólio, desenvolvido para praticar programação orientada a objetos, banco de dados, APIs, testes automatizados e organização de software.
