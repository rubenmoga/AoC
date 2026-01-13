import math

result: int = 0

with open('input.txt', 'r') as file:
    content = file.read()
    ranges = content.split(',')

def BuscaPatron(inicio, fin):
    global result

    for n in range(inicio, fin+1):

        cifras = int(math.log10(n)+1) # Cuenta el numero de cifras que tiene el número
        c1 = n % 10**(int(cifras/2))
        c2 = int(n /10**(int(cifras/2)))

        x1 = n % 10**(int(cifras/3))
        aux = int(n /10**(int(cifras/3)))
        x2 = aux % 10**(int(cifras/3))
        x3 = int(aux /10**(int(cifras/3)))

        z1 = n % 10**(int(cifras/5))
        aux = int(n /10**(int(cifras/5)))
        z2 = aux % 10**(int(cifras/5))
        aux = int(aux /10**(int(cifras/5)))
        z3 = aux % 10**(int(cifras/5))
        aux = int(aux /10**(int(cifras/5)))
        z4 = aux % 10**(int(cifras/5))
        z5 = int(aux /10**(int(cifras/5)))

        k1 = n % 10**(int(cifras/7))
        aux = int(n /10**(int(cifras/7)))
        k2 = aux % 10**(int(cifras/7))
        aux = int(aux /10**(int(cifras/7)))
        k3 = aux % 10**(int(cifras/7))
        aux = int(aux /10**(int(cifras/7)))
        k4 = aux % 10**(int(cifras/7))
        aux = int(aux /10**(int(cifras/7)))
        k5 = aux % 10**(int(cifras/7))
        aux = int(aux /10**(int(cifras/7)))
        k6 = aux % 10**(int(cifras/7))
        k7 = int(aux /10**(int(cifras/7)))


        if (c1 == c2) or (x1 == x2 == x3) or (z1 == z2 == z3 == z4 == z5) or (k1 == k2 == k3 == k4 == k5 == k6 == k7):
            print(n)
            result += n
        


for R in ranges:
    r = R.split('-')
    BuscaPatron(int(r[0]), int(r[1]))

print(result)