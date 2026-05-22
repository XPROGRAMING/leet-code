x = [5, 6, -15, 2, 4, -1, 12, -8]

maior = 0
sub = []

for i in range(len(x)-1):
    soma = x[i] + x[i+1]

    if soma > maior:
        maior = soma
        sub = [x[i], x[i+1]]


print("A maior soma de dois numeros em sequencia e: ",sub)