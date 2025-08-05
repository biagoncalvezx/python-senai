pasta='pasta.txt'
print('Nomes do arquivo: pasta.txt \n')
with open(pasta, 'r') as arquivo:
    conteudo = arquivo.read()
print(conteudo)