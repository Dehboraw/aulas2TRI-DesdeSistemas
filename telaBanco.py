from conta import Conta
conta1 = Conta("Débora", 2905, "0349-6", "154.268.596-02")
conta1.extrato()
conta1.deposito(800)
conta1.extrato()
conta1.saque(100)
conta1.extrato()
conta2 = Conta("Patrique", 2895, "2361-4", "111.111.111-11")
conta2.extrato()
conta1.transferir(200, conta2)
conta2.extrato()
conta1.extrato()
conta2.titular = "Patrick"
print(f'''Olá, {conta2.titular}! :)\nAgência: {conta2.agencia} 
Conta: {conta2.numero}
Saldo: {conta2.saldo}
Senha: {conta2.senha}
Chaves pix: {conta2.chavepix}''')
