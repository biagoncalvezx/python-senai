pasta="arquivo.txt"
i=0
while True:
    nome=str(input('Digite o nome ou escreva sair para sair:'))
    if nome=="sair":
        break
    else:
        nota=str(input('Digite a nota final do aluno: '))
        i+=1
        with open (pasta, 'a') as arquivo:
            arquivo.write(f'{i}: {nome} = {nota}\n')
print("Nomes arquivados!")

                   
             