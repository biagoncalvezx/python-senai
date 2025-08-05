frase=(input("Digite uma frase: "))
contagem = 0
for letra in frase:
    if letra.lower() in 'aeiou':
        contagem += 1 
print(f"Essa frase tem {contagem} vogais.")