from banco.conta import Conta

conta = Conta("Arthur", "001")

print("=== TESTE DA CONTA ===")

conta.consultar_saldo()

print("\nRealizando depósito...")
conta.depositar(500)

print("\nConsultando saldo atualizado...")
conta.consultar_saldo()