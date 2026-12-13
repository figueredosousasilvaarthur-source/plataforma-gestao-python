
# Plataforma de Gestão Python

Sistema de gestão desenvolvido em Python, com banco de dados SQLite e API REST usando FastAPI.

## Funcionalidades

### Sistema bancário
- Criar contas.
- Consultar contas.
- Listar contas.
- Depositar valores.
- Sacar valores.
- Consultar extrato.

### Gerenciamento de veículos
- Cadastrar veículos.
- Listar veículos.
- Pesquisar por modelo.
- Atualizar veículos por ID.
- Remover veículos por ID.

### Gerenciamento de tarefas
- Adicionar tarefas.
- Listar tarefas.
- Editar tarefas por ID.
- Concluir tarefas.
- Remover tarefas.
- Filtrar tarefas pendentes.
- Filtrar tarefas concluídas.

### Gerador de nomes
- Adicionar nomes.
- Impedir nomes duplicados.
- Listar nomes.
- Sortear nomes.

### API
- API REST construída com FastAPI.
- Documentação automática.
- Operações CRUD para tarefas e veículos.
- Operações bancárias por requisições HTTP.

## Tecnologias

- Python
- SQLite
- FastAPI
- Pydantic
- Unittest
- Git e GitHub

## Estrutura do projeto

```text
plataforma-gestao-python/
├── main.py
├── banco/
│   ├── __init__.py
│   ├── banco.py
│   └── conta.py
├── banco_de_dados/
│   ├── __init__.py
│   └── conexao.py
├── nomes/
│   ├── __init__.py
│   └── gerador.py
├── veiculos/
│   ├── __init__.py
│   └── veiculo.py
├── tarefas/
│   ├── __init__.py
│   └── gerenciador.py
├── api/
│   ├── __init__.py
│   └── rotas.py
├── testes/
│   ├── __init__.py
│   ├── test_banco.py
│   ├── test_nomes.py
│   ├── test_veiculos.py
│   └── test_tarefas.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Instalação

Clone o repositório:

```bash
git clone https://github.com/figueredosousasilvaarthur-source/plataforma-gestao-python.git
```

Entre na pasta:

```bash
cd plataforma-gestao-python
```

Crie um ambiente virtual:

```bash
python -m venv venv
```

Ative no Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Executar o sistema

```bash
python main.py
```

## Executar os testes

```bash
python -m unittest discover -s testes -p "test_*.py" -v
```

## Executar a API

```bash
uvicorn api.rotas:app --reload
```

Acesse a documentação interativa:

http://127.0.0.1:8000/docs

## Banco de dados

O projeto utiliza SQLite. O banco é criado automaticamente em:

`banco_de_dados/plataforma.db`

## Objetivo

Projeto de estudo e portfólio para demonstrar conhecimentos em programação orientada a objetos, persistência de dados, operações CRUD, APIs REST e testes automatizados.
