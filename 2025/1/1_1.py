dial: int = 50 # Variable que representa la posición del dial
pm : bool = 0 # 0 = + ; 1 = -
result : int = 0; # Resultado final

def suma(data):
    global dial, result
    for aux in range(data):
        dial += 1
        if dial == 100:
            dial = 0
        if dial == 0:
            result += 1

def resta(data):
    global dial, result
    for aux in range(data):
        dial -= 1
        if dial == -1:
            dial = 99
        if dial == 0:
            result += 1



with open('input.txt', 'r') as file:
    for line in file:
        dato = line

        if dato[0] == 'R':
            pm = 0
        elif dato[0] == 'L':
            pm = 1
        else:
            print("Error en los datos")
            exit

        match pm:
            case 0:
                suma(int(dato[1:])) 
            case 1:
                resta(int(dato[1:]))


print(result)
