import random
lista_n=[]
sorteados=[]
while True:
    resposta=str(input("Digite os nomes para o sorteio ([S] para sair): "))
    if resposta=="S":
        break
    lista_n.append(resposta)
while lista_n:
    sorteado= random.choice(lista_n)
    sorteados.append(sorteado)
    lista_n.remove(sorteado)
print(sorteados)