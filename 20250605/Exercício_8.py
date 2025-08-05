soma=0
maior=0
menor=99*99999
print("Digite 7 números!")
for i in range(7):
    n=int(input("Digite um número inteiro: "))
    soma = soma+n
    if n>maior:
        maior=n
    if n<menor and n<=maior:
        menor=n
media=soma/7
print(f"O maior número é: {maior}, o menor: {menor} e a média dos números é {media:.1f}")