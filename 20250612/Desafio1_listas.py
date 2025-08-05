lista = []
pares= []
impares= []
soma=0
while True:
    n=int(input("Digite um número inteiro (0 para sair): "))
    if n==0:
        break
    lista.append(n)
    soma+=n
    for i in lista:
        if i%2 == 0:
            if i not in pares:
                pares.append(i)
        else:
            if i not in impares:
                impares.append(i)
lista.sort()
pares.sort()
impares.sort()
print(f"Números digitados em ordem crescente: {lista}, a soma dos números é: {soma}")
print(f"Números pares: {pares}")
print(f"Números impares: {impares}")