# Exemplo 2 - Fatorial recursivo

def fatorial(numero):
    # Caso base
    if numero == 0:
        return 1

    # Caso recursivo
    return numero * fatorial(numero - 1)


# Programa principal
numero = 5
resultado = fatorial(numero)
print("Fatorial:", resultado)
