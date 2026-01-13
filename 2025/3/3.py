res = 0

with open('input.txt', 'r') as file:
    matriz = []
    for line in file:
        matriz.append(line.strip())

    for i in range(len(matriz)):
        matriz[i] = list(matriz[i])

    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            matriz[i][j] = int(matriz[i][j])


for i in range(len(matriz)):
    h1 = 0
    p1 = 0
    h2 = 0

    for j in range(len(matriz[i])-1):
        if h1 < matriz[i][j]:
            h1 = matriz[i][j]
            p1 = j
    for j in range(p1+1, len(matriz[i])):
        if h2 < matriz[i][j]:
            h2 = matriz[i][j]

    res += int(str(h1) + str(h2))

print(res)


