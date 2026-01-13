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
    p = 0
    h = [0 for _ in range(12)]
    aux = 0
    res_str = ""

    for j in range(len(matriz[i])-11):
        if h[0] < matriz[i][j]:
            h[0] = matriz[i][j]
            p = j

    for k in range(10,-1,-1):
        for j in range(p+1, len(matriz[i])-k):
            if h[k+(-9+2*aux)] < matriz[i][j]:
                h[k+(-9+2*aux)] = matriz[i][j]
                p = j
        aux += 1

    for j in range(len(h)):
        res_str += str(h[j])

    res += int(res_str)

print(res)




