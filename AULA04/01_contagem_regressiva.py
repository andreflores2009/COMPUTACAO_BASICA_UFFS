# Exemplo 1 - Contagem regressiva

def contagemRegressiva(numero):
    # Caso base
    if numero == 0:
        return

    print(numero)
    # Caso recursivo
    contagemRegressiva(numero - 1)


# Programa principal
contagemRegressiva(5)
