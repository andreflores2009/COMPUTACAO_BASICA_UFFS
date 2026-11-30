# Exemplo 3 - Soma recursiva

def somarNumeros(numero):
    # Caso base
    if numero == 0:
        return 0

    # Caso recursivo
    return numero + somarNumeros(numero - 1)


# Programa principal
numero = 5
resultado = somarNumeros(numero)
print("Soma:", resultado)
