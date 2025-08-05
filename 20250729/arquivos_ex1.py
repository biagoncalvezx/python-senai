nome_do_arquivo = 'exemplo.txt'
with open (nome_do_arquivo, 'w') as arquivo:
    arquivo.write("Hello, sesi!\n")
    arquivo.write('Segunda linha do texto.\n')


    
nome_do_arquivo = 'exemplo.txt'
with open (nome_do_arquivo, 'a') as arquivo:
    arquivo.write('Linha adicionada ao final do arquivo.\n')



with open (nome_do_arquivo, 'r') as arquivo:
    conteudo = arquivo.read()
    print(conteudo)


    
