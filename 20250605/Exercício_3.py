nome = (input("Digite seu nome: "))
senha = (input("Digite sua senha: "))
while senha == nome:
    print("Tente novamente, sua senha não pode ser igual ao nome de usuário!")
    senha = (input("Digite a senha: "))
    print("Dados aceitos!")