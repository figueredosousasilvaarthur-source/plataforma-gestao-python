
from banco_de_dados.conexao import criar_tabelas
from banco.banco import Banco
from nomes.gerador import GeradorNomes
from veiculos.veiculo import Veiculo, GerenciadorVeiculos
from tarefas.gerenciador import Tarefa, GerenciadorTarefas


def menu_bancario(banco):
    while True:
        print("\n=== SISTEMA BANCÁRIO ===")
        print("1 - Criar conta")
        print("2 - Listar contas")
        print("3 - Consultar conta")
        print("4 - Depositar")
        print("5 - Sacar")
        print("6 - Consultar extrato")
        print("0 - Voltar")

        opcao = input("Escolha: ")

        try:
            if opcao == "1":
                conta = banco.criar_conta(input("Titular: "))
                print(f"Conta criada: {conta.numero}")

            elif opcao == "2":
                for conta in banco.listar_contas():
                    print(conta.apresentar())

            elif opcao == "3":
                conta = banco.buscar_conta(input("Número: "))
                print(conta.apresentar() if conta else "Conta não encontrada.")

            elif opcao == "4":
                numero = input("Número da conta: ")
                valor = float(input("Valor do depósito: R$ "))
                print("Depósito realizado." if banco.depositar(numero, valor)
                      else "Conta não encontrada.")

            elif opcao == "5":
                numero = input("Número da conta: ")
                valor = float(input("Valor do saque: R$ "))
                print("Saque realizado." if banco.sacar(numero, valor)
                      else "Conta inexistente ou saldo insuficiente.")

            elif opcao == "6":
                numero = input("Número da conta: ")
                for item in banco.extrato(numero):
                    print(f'{item["data"]} | {item["tipo"]} | R$ {item["valor"]:.2f}')

            elif opcao == "0":
                break

            else:
                print("Opção inválida.")

        except ValueError as erro:
            print(f"Erro: {erro}")


def menu_veiculos(gerenciador):
    while True:
        print("\n=== VEÍCULOS ===")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Pesquisar por modelo")
        print("4 - Atualizar por ID")
        print("5 - Remover por ID")
        print("0 - Voltar")

        opcao = input("Escolha: ")

        try:
            if opcao == "1":
                veiculo = Veiculo(
                    input("Marca: "),
                    input("Modelo: "),
                    int(input("Ano: "))
                )
                gerenciador.cadastrar(veiculo)
                print(f"Veículo cadastrado com ID {veiculo.id}.")

            elif opcao == "2":
                gerenciador.listar()

            elif opcao == "3":
                veiculo = gerenciador.pesquisar(input("Modelo: "))
                print(veiculo.apresentar() if veiculo else "Não encontrado.")

            elif opcao == "4":
                resultado = gerenciador.atualizar_por_id(
                    int(input("ID: ")),
                    input("Nova marca: "),
                    input("Novo modelo: "),
                    int(input("Novo ano: "))
                )
                print("Atualizado." if resultado else "Veículo não encontrado.")

            elif opcao == "5":
                resultado = gerenciador.remover_por_id(int(input("ID: ")))
                print("Removido." if resultado else "Veículo não encontrado.")

            elif opcao == "0":
                break

            else:
                print("Opção inválida.")

        except ValueError as erro:
            print(f"Erro: {erro}")


def menu_tarefas(gerenciador):
    while True:
        print("\n=== TAREFAS ===")
        print("1 - Adicionar")
        print("2 - Listar todas")
        print("3 - Listar pendentes")
        print("4 - Listar concluídas")
        print("5 - Concluir por ID")
        print("6 - Editar por ID")
        print("7 - Remover por ID")
        print("0 - Voltar")

        opcao = input("Escolha: ")

        try:
            if opcao == "1":
                tarefa = Tarefa(
                    input("Título: "),
                    input("Descrição: ")
                )
                gerenciador.adicionar(tarefa)
                print(f"Tarefa criada com ID {tarefa.id}.")

            elif opcao == "2":
                gerenciador.listar()

            elif opcao == "3":
                gerenciador.listar_pendentes()

            elif opcao == "4":
                gerenciador.listar_concluidas()

            elif opcao == "5":
                resultado = gerenciador.concluir_por_id(
                    int(input("ID da tarefa: "))
                )
                print("Tarefa concluída." if resultado else "Tarefa não encontrada.")

            elif opcao == "6":
                resultado = gerenciador.editar_por_id(
                    int(input("ID: ")),
                    input("Novo título: "),
                    input("Nova descrição: ")
                )
                print("Tarefa editada." if resultado else "Tarefa não encontrada.")

            elif opcao == "7":
                resultado = gerenciador.remover_por_id(
                    int(input("ID da tarefa: "))
                )
                print("Tarefa removida." if resultado else "Tarefa não encontrada.")

            elif opcao == "0":
                break

            else:
                print("Opção inválida.")

        except ValueError as erro:
            print(f"Erro: {erro}")


def menu_nomes(gerador):
    while True:
        print("\n=== GERADOR DE NOMES ===")
        print("1 - Adicionar nome")
        print("2 - Listar nomes")
        print("3 - Sortear nome")
        print("0 - Voltar")

        opcao = input("Escolha: ")

        try:
            if opcao == "1":
                resultado = gerador.adicionar(input("Nome: "))
                print("Nome adicionado." if resultado else "Nome já cadastrado.")

            elif opcao == "2":
                for nome in gerador.listar():
                    print(nome)

            elif opcao == "3":
                nome = gerador.gerar()
                print(nome if nome else "Cadastre nomes primeiro.")

            elif opcao == "0":
                break

            else:
                print("Opção inválida.")

        except ValueError as erro:
            print(f"Erro: {erro}")


def main():
    criar_tabelas()

    banco = Banco()
    veiculos = GerenciadorVeiculos()
    tarefas = GerenciadorTarefas()
    nomes = GeradorNomes()

    while True:
        print("\n==============================")
        print("     PLATAFORMA DE GESTÃO")
        print("==============================")
        print("1 - Sistema bancário")
        print("2 - Gerenciar veículos")
        print("3 - Gerenciar tarefas")
        print("4 - Gerador de nomes")
        print("0 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            menu_bancario(banco)
        elif opcao == "2":
            menu_veiculos(veiculos)
        elif opcao == "3":
            menu_tarefas(tarefas)
        elif opcao == "4":
            menu_nomes(nomes)
        elif opcao == "0":
            print("Programa encerrado.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
