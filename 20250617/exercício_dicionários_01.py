traducao={'amor': 'love', 'feliz': 'happy', 'triste': 'sad', 'amigo': 'friend', 'irmã': 'sister'}
for chave,valor in traducao.items():
    resp=str(input("Digite uma palavra para conferir sua tradução: ")).lower()
    if resp in traducao:
        print(f"{resp} em inglês é {traducao[resp]}")
    else:
        print("Essa palavra não está no dicionário.")