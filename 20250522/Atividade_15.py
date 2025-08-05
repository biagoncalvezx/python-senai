nome=str(input("Digite seu nome: "))
idade=int(input("Digite sua idade: "))
tem_cnh=str(input("Você tem carteira? (sim/não)"))
tem_veiculo=str(input("Você possui veículo? (sim/não)"))
if idade >= 18: 
    if tem_cnh == "sim":
        if tem_veiculo == "sim":
         print("Você pode dirigir!")
        else:
            print("Você não tem veículo!")
    else:
        print("Você não tem carteira!")
else:
    print("Você não tem idade!")

