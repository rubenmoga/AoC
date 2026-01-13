import math

result: int = 0

with open('input.txt', 'r') as file:
    content = file.read()
    ranges = content.split(',')

def BuscaPatron(inicio, fin):
    global result

    for n in range(inicio, fin+1):
        cifras = int(math.log10(n)+1)
        m = n % 10**(int(cifras/2))
        s = int(n /10**(int(cifras/2)))

        if s == m:
            result += n


for R in ranges:
    r = R.split('-')
    BuscaPatron(int(r[0]), int(r[1]))

print(result)
