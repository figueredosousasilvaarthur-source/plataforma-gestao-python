
from banco.banco import Banco
from banco_de_dados.conexao import criar_tabelas
from nomes.gerador import GeradorNomes
from veiculos.veiculo import Veiculo, GerenciadorVeiculos
from tarefas.gerenciador import Tarefa, GerenciadorTarefas


def menu_bancario(banco):
    while True:
        print("\n=== SISTEMA BANCÁRIO ===")
        print("1 - Criar conta")
        print("2 - Consultar saldo")
        print("3 - Depositar")
        print("4 - Sacar")
        print("5 - Histórico")
        print("6 - Listar contas")
        print("0 - Voltar")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            titular = input("Nome do titular: ").strip()

            if titular:
                banco.criar_conta(titular)
            else:
                print("Nome inválido.")

        elif opcao in ("2", "3", "4", "5"):
            numero = input("Número da conta: ").strip()
            conta = banco.buscar_conta(numero)

            if conta is None:
                continue

            if opcao == "2":
                conta.consultar_saldo()

            elif opcao == "3":
                try:
                    valor = float(input("Valor do depósito: "))
                    conta.depositar(valor)
                except ValueError:
                    print("Digite um número válido.")

            elif opcao == "4":
                try:
                    valor = float(input("Valor do saque: "))
                    conta.sacar(valor)
                except ValueError:
                    print("Digite um número válido.")

            elif opcao == "5":
                conta.consultar_historico()

        elif opcao == "6":
            banco.listar_contas()

        elif opcao == "0":
            break

        else:
            print("Opção inválida.")


def menu_nomes(gerador):
    while True:
        print("\n=== GERADOR DE NOMES ===")
        print("1 - Gerar um nome")
        print("2 - Gerar vários nomes")
        print("3 - Adicionar nome")
        print("4 - Adicionar sobrenome")
        print("0 - Voltar")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            print(gerador.gerar())

        elif opcao == "2":
            try:
                quantidade = int(input("Quantidade: "))

                if quantidade <= 0:
                    print("Digite uma quantidade positiva.")
                else:
                    for nome in gerador.gerar_varios(quantidade):
                        print(nome)

            except ValueError:
                print("Digite um número inteiro.")

        elif opcao == "3":
            nome = input("Novo nome: ").strip()
            print(
                "Adicionado!" if gerador.adicionar_nome(nome)
                else "Nome inválido ou já cadastrado."
            )

        elif opcao == "4":
            sobrenome = input("Novo sobrenome: ").strip()
            print(
                "Adicionado!" if gerador.adicionar_sobrenome(sobrenome)
                else "Sobrenome inválido ou já cadastrado."
            )

        elif opcao == "0":
            break

        else:
            print("Opção inválida.")


def menu_veiculos(gerenciador):
    while True:
        print("\n=== SISTEMA DE VEÍCULOS ===")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Pesquisar")
        print("4 - Remover")
        print("0 - Voltar")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            marca = input("Marca: ").strip()
            modelo = input("Modelo: ").strip()

            try:
                ano = int(input("Ano: "))

                if not marca or not modelo or ano <= 0:
                    print("Dados inválidos.")
                else:
                    gerenciador.cadastrar(
                        Veiculo(marca, modelo, ano)
                    )

            except ValueError:
                print("Digite um ano válido.")

        elif opcao == "2":
            gerenciador.listar()

        elif opcao == "3":
            modelo = input("Modelo para pesquisar: ").strip()
            veiculo = gerenciador.pesquisar(modelo)

            if veiculo:
                print(veiculo.apresentar())
            else:
                print("Veículo não encontrado.")

        elif opcao == "4":
            modelo = input("Modelo para remover: ").strip()

            if gerenciador.remover(modelo):
                print("Veículo removido.")
            else:
                print("Veículo não encontrado.")

        elif opcao == "0":
            break

        else:
            print("Opção inválida.")


def menu_tarefas(gerenciador):
    while True:
        print("\n=== GERENCIADOR DE TAREFAS ===")
        print("1 - Criar tarefa")
        print("2 - Listar tarefas")
        print("3 - Concluir tarefa")
        print("4 - Remover tarefa")
        print("0 - Voltar")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            titulo = input("Título: ").strip()
            descricao = input("Descrição: ").strip()

            if titulo:
                gerenciador.adicionar(
                    Tarefa(titulo, descricao)
                )
            else:
                print("O título é obrigatório.")

        elif opcao == "2":
            gerenciador.listar()

        elif opcao in ("3", "4"):
            gerenciador.listar()

            try:
                numero = int(input("Número da tarefa: ")) - 1

                if opcao == "3":
                    sucesso = gerenciador.concluir(numero)
                    print(
                        "Tarefa concluída!" if sucesso
                        else "Número inválido."
                    )
                else:
                    sucesso = gerenciador.remover(numero)
                    print(
                        "Tarefa removida!" if sucesso
                        else "Número inválido."
                    )

            except ValueError:
                print("Digite um número válido.")

        elif opcao == "0":
            break

        else:
            print("Opção inválida.")


def main():
    # Prepara o banco de dados SQLite.
    criar_tabelas()

    # Inicializa os sistemas.
    banco = Banco("Plataforma de Gestão")
    gerador = GeradorNomes()
    veiculos = GerenciadorVeiculos()
    tarefas = GerenciadorTarefas()

    while True:
        print("\n==============================")
        print("     PLATAFORMA DE GESTÃO")
        print("==============================")
        print("1 - Sistema bancário")
        print("2 - Gerador de nomes")
        print("3 - Sistema de veículos")
        print("4 - Gerenciador de tarefas")
        print("5 - API (instruções)")
        print("0 - Sair")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            menu_bancario(banco)

        elif opcao == "2":
            menu_nomes(gerador)

        elif opcao == "3":
            menu_veiculos(veiculos)

        elif opcao == "4":
            menu_tarefas(tarefas)

        elif opcao == "5":
            print("\nPara iniciar a API, execute no terminal:")
            print("uvicorn api.rotas:app --reload")

        elif opcao == "0":
            print("Encerrando a plataforma...")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
