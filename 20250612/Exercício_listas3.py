lista=[]
lista2=[]
lista3=[]
while True:
    resposta=int(input("Digite um número inteiro (0 para sair): "))
    if resposta ==0:
        break
    lista.append(resposta)
    lista.sort()
for i in lista:
    if lista.count(i)>=2:
            if i not in lista2:
                lista2.append(i)
    else:
        lista3.append(i)
print(F"Números em ordem crescente: {lista}")
print(F"Números que se repetiram: {lista2}")
print(F"Números que não se repetiram: {lista3}")