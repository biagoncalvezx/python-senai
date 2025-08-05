pasta='pasta.txt'
copia='copia.txt'
print('Nomes do arquivo: pasta.txt \n')
with open(pasta, 'r') as arquivo:
    conteudo = arquivo.read()
with open(copia, 'a') as arquivo:
    arquivo.write(f'{conteudo}')
print('Copiado para copia.txt')