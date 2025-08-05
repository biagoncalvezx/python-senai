lista=[]
while True:
    resposta=str(input("Digite palavras: "))
    if resposta=="0":
        break
    lista.append(resposta)
palavra=str(input("Qual a palavra que deseja contar?: "))
qnt=lista.count(palavra)
print(F"Você digitou {palavra} {qnt} vezes")
