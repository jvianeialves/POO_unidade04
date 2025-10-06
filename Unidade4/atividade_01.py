print("Hello wolrd")
import random
from datetime import datetime

class Usuario:
    def __init__(self, rg=0, cpf=0, nome="", data_nascimento=datetime.now()):
        self.rg = rg
        self.cpf = cpf
        self.nome = nome
        self.data_nascimento = data_nascimento

    def set_rg(self, rg):
        self.rg = rg

    def set_cpf(self, cpf):
        self.cpf = cpf

    def set_nome(self, nome):
        self.nome = nome

    def set_data_nascimento(self, data_nascimento):
        self.data_nascimento = data_nascimento

class Conta:
    def __init__(self, agencia=random.randint(0, 999), usuario=None, data_abertura=datetime.now(), saldo=0.0):
        self.agencia = agencia
        self.usuario = usuario
        self.data_abertura = data_abertura
        self.saldo = saldo

    def consultar_saldo(self):
        return self.saldo

    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R$ {valor:.2f} realizado.")

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado.")
        else:
            print("Saldo insuficiente.")

    def transferir(self, valor, conta_destino):
        if valor <= self.saldo:
            self.saldo -= valor
            conta_destino.depositar(valor)
            print(f"Transferência de R$ {valor:.2f} realizada.")
        else:
            print("Saldo insuficiente.")

class ContaPoupanca(Conta):
    def __init__(self, taxa_juros=0.01, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.taxa_juros = taxa_juros

    def aplicar_juros(self):
        juros = self.saldo * self.taxa_juros
        self.depositar(juros)
        print(f"Juros de R$ {juros:.2f} aplicados.")

class ContaCorrente(Conta):
    def __init__(self, limite=0, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.limite = limite

    def sacar(self, valor):
        if valor <= self.saldo + self.limite:
            self.saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado.")
        else:
            print("Saldo insuficiente, incluindo limite.")

class ContaEspecial(ContaCorrente):
    def __init__(self, limite_especial=0, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.limite_especial = limite_especial

    def sacar(self, valor):
        if valor <= self.saldo + self.limite + self.limite_especial:
            self.saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado.")
        else:
            print("Saldo insuficiente, incluindo limite e limite especial.")

# Instanciando objetos
usuario = Usuario()
usuario.set_rg(123456789)
usuario.set_cpf(987654321)
usuario.set_nome("João Silva")
usuario.set_data_nascimento(datetime.strptime("01/01/1990", '%d/%m/%Y'))

conta_poupanca = ContaPoupanca(usuario=usuario, saldo=1000)
conta_corrente = ContaCorrente(usuario=usuario, saldo=500, limite=300)
conta_especial = ContaEspecial(usuario=usuario, saldo=200, limite=500, limite_especial=200)

# Testando os métodos
print("\nConta Poupança:")
conta_poupanca.aplicar_juros()
print(f"Saldo: R$ {conta_poupanca.consultar_saldo():.2f}")

print("\nConta Corrente:")
conta_corrente.sacar(600)  # Teste de saque com limite
print(f"Saldo: R$ {conta_corrente.consultar_saldo():.2f}")

print("\nConta Especial:")
conta_especial.sacar(800)  # Teste de saque com limite especial
print(f"Saldo: R$ {conta_especial.consultar_saldo():.2f}")
