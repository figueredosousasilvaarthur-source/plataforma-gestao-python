
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from banco.banco import Banco
from tarefas.gerenciador import Tarefa, GerenciadorTarefas
from veiculos.veiculo import Veiculo, GerenciadorVeiculos


app = FastAPI(
    title="Plataforma de Gestão",
    description="API para gerenciamento bancário, tarefas e veículos.",
    version="2.0.0"
)

banco = Banco()
tarefas = GerenciadorTarefas()
veiculos = GerenciadorVeiculos()


class ContaEntrada(BaseModel):
    titular: str = Field(min_length=1)


class ValorEntrada(BaseModel):
    valor: float = Field(gt=0)


class TarefaEntrada(BaseModel):
    titulo: str = Field(min_length=1)
    descricao: str = ""


class VeiculoEntrada(BaseModel):
    marca: str = Field(min_length=1)
    modelo: str = Field(min_length=1)
    ano: int = Field(ge=1886)


@app.get("/")
def inicio():
    return {
        "mensagem": "API da Plataforma de Gestão funcionando!",
        "documentacao": "/docs"
    }


# CONTAS

@app.post("/contas", status_code=201)
def criar_conta(dados: ContaEntrada):
    try:
        conta = banco.criar_conta(dados.titular)
        return {
            "numero": conta.numero,
            "titular": conta.titular,
            "saldo": conta.saldo
        }
    except ValueError as erro:
        raise HTTPException(status_code=400, detail=str(erro))


@app.get("/contas")
def listar_contas():
    return [
        {
            "numero": conta.numero,
            "titular": conta.titular,
            "saldo": conta.saldo
        }
        for conta in banco.listar_contas()
    ]


@app.get("/contas/{numero}")
def consultar_conta(numero: str):
    conta = banco.buscar_conta(numero)

    if conta is None:
        raise HTTPException(status_code=404, detail="Conta não encontrada.")

    return {
        "numero": conta.numero,
        "titular": conta.titular,
        "saldo": conta.saldo
    }


@app.post("/contas/{numero}/depositar")
def depositar(numero: str, dados: ValorEntrada):
    try:
        resultado = banco.depositar(numero, dados.valor)
    except ValueError as erro:
        raise HTTPException(status_code=400, detail=str(erro))

    if not resultado:
        raise HTTPException(status_code=404, detail="Conta não encontrada.")

    return {"mensagem": "Depósito realizado."}


@app.post("/contas/{numero}/sacar")
def sacar(numero: str, dados: ValorEntrada):
    try:
        resultado = banco.sacar(numero, dados.valor)
    except ValueError as erro:
        raise HTTPException(status_code=400, detail=str(erro))

    if not resultado:
        raise HTTPException(
            status_code=400,
            detail="Conta inexistente ou saldo insuficiente."
        )

    return {"mensagem": "Saque realizado."}


@app.get("/contas/{numero}/extrato")
def consultar_extrato(numero: str):
    if banco.buscar_conta(numero) is None:
        raise HTTPException(status_code=404, detail="Conta não encontrada.")

    return [
        {
            "tipo": registro["tipo"],
            "valor": registro["valor"],
            "data": registro["data"]
        }
        for registro in banco.extrato(numero)
    ]


# TAREFAS

@app.post("/tarefas", status_code=201)
def adicionar_tarefa(dados: TarefaEntrada):
    try:
        tarefa = tarefas.adicionar(
            Tarefa(dados.titulo, dados.descricao)
        )

        return {
            "id": tarefa.id,
            "titulo": tarefa.titulo,
            "descricao": tarefa.descricao,
            "concluida": tarefa.concluida
        }

    except ValueError as erro:
        raise HTTPException(status_code=400, detail=str(erro))


@app.get("/tarefas")
def listar_tarefas(status: str = "todas"):
    if status == "pendentes":
        resultado = tarefas.listar_pendentes(retornar=True)
    elif status == "concluidas":
        resultado = tarefas.listar_concluidas(retornar=True)
    elif status == "todas":
        resultado = tarefas.listar(retornar=True)
    else:
        raise HTTPException(
            status_code=400,
            detail="Use: todas, pendentes ou concluidas."
        )

    return [
        {
            "id": tarefa.id,
            "titulo": tarefa.titulo,
            "descricao": tarefa.descricao,
            "concluida": tarefa.concluida
        }
        for tarefa in resultado
    ]


@app.put("/tarefas/{tarefa_id}")
def editar_tarefa(tarefa_id: int, dados: TarefaEntrada):
    try:
        resultado = tarefas.editar_por_id(
            tarefa_id,
            dados.titulo,
            dados.descricao
        )
    except ValueError as erro:
        raise HTTPException(status_code=400, detail=str(erro))

    if not resultado:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")

    return {"mensagem": "Tarefa atualizada."}


@app.patch("/tarefas/{tarefa_id}/concluir")
def concluir_tarefa(tarefa_id: int):
    if not tarefas.concluir_por_id(tarefa_id):
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")

    return {"mensagem": "Tarefa concluída."}


@app.delete("/tarefas/{tarefa_id}")
def remover_tarefa(tarefa_id: int):
    if not tarefas.remover_por_id(tarefa_id):
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")

    return {"mensagem": "Tarefa removida."}


# VEÍCULOS

@app.post("/veiculos", status_code=201)
def cadastrar_veiculo(dados: VeiculoEntrada):
    try:
        veiculo = veiculos.cadastrar(
            Veiculo(dados.marca, dados.modelo, dados.ano)
        )

        return {
            "id": veiculo.id,
            "marca": veiculo.marca,
            "modelo": veiculo.modelo,
            "ano": veiculo.ano
        }

    except ValueError as erro:
        raise HTTPException(status_code=400, detail=str(erro))


@app.get("/veiculos")
def listar_veiculos():
    return [
        {
            "id": veiculo.id,
            "marca": veiculo.marca,
            "modelo": veiculo.modelo,
            "ano": veiculo.ano
        }
        for veiculo in veiculos.listar(retornar=True)
    ]


@app.get("/veiculos/{veiculo_id}")
def consultar_veiculo(veiculo_id: int):
    resultado = next(
        (
            veiculo
            for veiculo in veiculos.listar(retornar=True)
            if veiculo.id == veiculo_id
        ),
        None
    )

    if resultado is None:
        raise HTTPException(status_code=404, detail="Veículo não encontrado.")

    return {
        "id": resultado.id,
        "marca": resultado.marca,
        "modelo": resultado.modelo,
        "ano": resultado.ano
    }


@app.put("/veiculos/{veiculo_id}")
def atualizar_veiculo(veiculo_id: int, dados: VeiculoEntrada):
    try:
        resultado = veiculos.atualizar_por_id(
            veiculo_id,
            dados.marca,
            dados.modelo,
            dados.ano
        )
    except ValueError as erro:
        raise HTTPException(status_code=400, detail=str(erro))

    if not resultado:
        raise HTTPException(status_code=404, detail="Veículo não encontrado.")

    return {"mensagem": "Veículo atualizado."}


@app.delete("/veiculos/{veiculo_id}")
def remover_veiculo(veiculo_id: int):
    if not veiculos.remover_por_id(veiculo_id):
        raise HTTPException(status_code=404, detail="Veículo não encontrado.")

    return {"mensagem": "Veículo removido."}
