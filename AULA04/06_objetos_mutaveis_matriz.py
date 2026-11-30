# Objetos mutáveis - Matriz

def alterarMatriz(matriz):
    # Multiplica cada elemento por dois
    for i in range(2):
        for j in range(2):
            matriz[i][j] = matriz[i][j] * 2


# Programa principal
matriz = [
    [1, 2],
    [3, 4]
]
alterarMatriz(matriz)

# Exibe a matriz modificada
for i in range(2):
    for j in range(2):
        print(matriz[i][j], end=" ")
    print()
