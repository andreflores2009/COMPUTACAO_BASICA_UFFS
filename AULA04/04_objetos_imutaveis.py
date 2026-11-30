# Objetos imutáveis - Atribuição ao parâmetro local

def alterarValor(numero):
    # Altera apenas a referência local
    numero = 50


# Programa principal
valor = 10
alterarValor(valor)
print(valor)
