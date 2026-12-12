
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from banco_de_dados.conexao import criar_tabelas

from nomes.gerador import GeradorNomes

from veiculos.veiculo import (
    Veiculo,
    GerenciadorVeiculos
)

from tarefas.gerenciador import (
    Tarefa,
    GerenciadorTarefas
)


criar_tabelas()

app = FastAPI(
    title="Plataforma de Gestão",
    description="API para gerenciamento de dados.",
    version="1.0.0"
)


gerador = GeradorNomes()
veiculos = GerenciadorVeiculos()
tarefas = GerenciadorTarefas()


class VeiculoEntrada(BaseModel):
    marca: str = Field(min_length=1)
    modelo: str = Field(min_length=1)
    ano: int = Field(ge=1886)


class TarefaEntrada(BaseModel):
    titulo: str = Field(min_length=1)
    descricao: str = ""


@app.get("/")
def inicio():
    return {
        "mensagem": "API da Plataforma de Gestão funcionando!"
    }


@app.get("/nomes")
def gerar_nome():
    return {
        "nome": gerador.gerar()
    }


@app.get("/veiculos")
def listar_veiculos():

    lista = veiculos.listar(retornar=True)

    return [
        {
            "id": veiculo.id,
            "marca": veiculo.marca,
            "modelo": veiculo.modelo,
            "ano": veiculo.ano
        }
        for veiculo in lista
    ]


@app.post("/veiculos", status_code=201)
def cadastrar_veiculo(dados: VeiculoEntrada):

    veiculo = Veiculo(
        dados.marca,
        dados.modelo,
        dados.ano
    )

    veiculos.cadastrar(veiculo)

    return {
        "mensagem": "Veículo cadastrado!",
        "id": veiculo.id
    }


@app.delete("/veiculos/{veiculo_id}")
def remover_veiculo(veiculo_id: int):

    sucesso = veiculos.remover_por_id(veiculo_id)

    if not sucesso:
        raise HTTPException(
            status_code=404,
            detail="Veículo não encontrado."
        )

    return {
        "mensagem": "Veículo removido!"
    }


@app.get("/tarefas")
def listar_tarefas():

    lista = tarefas.listar(retornar=True)

    return [
        {
            "id": tarefa.id,
            "titulo": tarefa.titulo,
            "descricao": tarefa.descricao,
            "concluida": tarefa.concluida
        }
        for tarefa in lista
    ]


@app.post("/tarefas", status_code=201)
def criar_tarefa(dados: TarefaEntrada):

    tarefa = Tarefa(
        dados.titulo,
        dados.descricao
    )

    tarefas.adicionar(tarefa)

    return {
        "mensagem": "Tarefa criada!",
        "id": tarefa.id
    }


@app.patch("/tarefas/{tarefa_id}/concluir")
def concluir_tarefa(tarefa_id: int):

    sucesso = tarefas.concluir_por_id(tarefa_id)

    if not sucesso:
        raise HTTPException(
            status_code=404,
            detail="Tarefa não encontrada."
        )

    return {
        "mensagem": "Tarefa concluída!"
    }


@app.delete("/tarefas/{tarefa_id}")
def remover_tarefa(tarefa_id: int):

    sucesso = tarefas.remover_por_id(tarefa_id)

    if not sucesso:
        raise HTTPException(
            status_code=404,
            detail="Tarefa não encontrada."
        )

    return {
        "mensagem": "Tarefa removida!"
    }
