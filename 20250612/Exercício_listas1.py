numero = []
soma=0
maior=0
menor=9999*99
produto=1
while True:
    resposta = int(input("Digite um número inteiro (0 para sair): "))
    if resposta==0:
        break
    numero.append(resposta)
    soma+=resposta
    produto=produto*resposta
    if resposta>maior:
        maior=resposta
    if resposta <menor and resposta <=maior:
        menor=resposta
print(f"Números digitados: {numero}, soma de todos os números: {soma}, o produto: {produto}. O maior número digitado foi o {maior}, enquanto o menor foi o {menor}.")