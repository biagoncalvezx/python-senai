idade_media_m= 0
idade_media_f= 0
idade_media_grupo= 0
quantidade_m= 0
quantidade_f= 0
homem=0
mulher=0
for i in range (5):
    idade=int(input("Digite a idade da pessoa: "))
    sexo =str(input("Digite o sexo da pessoa (m/f): ")).lower()
    if sexo == "m":
        idade_media_m += idade 
        quantidade_m += 1

    elif sexo == "f":
        idade_media_f += idade
        quantidade_f += 1

    if quantidade_f == 0:
     idade_media_f == quantidade_f
     homem = idade_media_m/quantidade_m
    
    elif quantidade_m == 0 :
       idade_media_m == quantidade_m
       mulher = idade_media_f/quantidade_f

    idade_media_grupo = idade_media_m + idade_media_f
    if i == 4:
        print("A idade média masculina é {}".format(homem))
        print("A idade média feminina é {}".format(mulher))
        print("A idade média do grupo é {}".format(idade_media_grupo/5))
        