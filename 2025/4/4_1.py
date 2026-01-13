result = 0
repeat = True

with open('input.txt', 'r') as file:
    matriz = []
    for line in file:
        matriz.append(line.strip())

    for i in range(len(matriz)):
        matriz[i] = list(matriz[i])

while repeat:
    repeat = False
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == "@":
                count = 0
                for k in range(-1,2,1):
                    for l in range(-1,2,1):
                        if i+k < 0 or j+l < 0 or i+k >= len(matriz) or j+l >= len(matriz[i]):
                            pass
                        elif k == 0 and l == 0:
                            pass
                        elif matriz[i+k][j+l] == "@":
                            count += 1

                if count < 4:
                    result += 1
                    matriz[i][j] = "x"
                    repeat = True

print(result)