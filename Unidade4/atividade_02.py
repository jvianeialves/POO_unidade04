class Restaurante:
    def __init__(self, nome_restaurante, tipo_cozinha):
        self.nome_restaurante = nome_restaurante
        self.tipo_cozinha = tipo_cozinha
        self.numeroServidos = 0

    def abrir_restaurante(self):
        print(f"O restaurante {self.nome_restaurante} está aberto!")

    def getNumeroServidos(self):
        return self.numeroServidos

    def setNumeroServidos(self, numero):
        self.numeroServidos = numero

    def incrementeNumeroServidos(self, quantidade):
        self.setNumeroServidos(self.getNumeroServidos() + quantidade)

    def __str__(self):
        return f"{self.nome_restaurante} - Tipo de Cozinha: {self.tipo_cozinha} - Clientes Atendidos: {self.numeroServidos}"

restaurante = Restaurante("Cat's Espethus", "Churrasquino")

print(f"Número de clientes atendidos: {restaurante.getNumeroServidos()}")

restaurante.setNumeroServidos(10)
print(f"Número de clientes atendidos após alteração: {restaurante.getNumeroServidos()}")

restaurante.incrementeNumeroServidos(5)
print(f"Número de clientes atendidos após incremento: {restaurante.getNumeroServidos()}")
