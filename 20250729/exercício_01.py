pasta= 'pasta.txt'
for i in range (3):
    nome=str(input('Digite um nome:'))
    with open(pasta, 'a') as arquivo:
        arquivo.write(f'{nome}\n')
