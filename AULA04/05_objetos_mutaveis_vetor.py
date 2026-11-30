# Objetos mutáveis - Vetor

def alterarVetor(vetor):
    # Modifica o primeiro elemento da lista compartilhada
    vetor[0] = 50


# Programa principal
numeros = [10, 20, 30]
print("Antes:", numeros)
alterarVetor(numeros)
print("Depois:", numeros)
