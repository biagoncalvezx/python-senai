lista={}
while True:
    nome=str(input('Digite o nome do contato: (fim para sair): '))
    if nome =='fim':
        break
    telefone=int(input('Digite o número de telefone: '))
    email=str(input('Digite o e-mail: '))
    lista[nome]=[telefone,email]
for nome,(telefone,email) in lista.items():
    print(f'Nome: {nome} - Telefone: {telefone} - Email: {email}')