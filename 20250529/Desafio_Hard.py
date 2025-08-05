altura=float(input("Digite a altura do seu reservatório de água (cm): "))
largura=float(input("Digite a largura do seu reservatório (cm): "))
comprimento=float(input("Digite o comprimento do seu reservatório (cm): "))
litros=altura*largura*comprimento/1000
print(f"A capacidade total do reservatório em litros é {litros}")
consumo=float(input("Agora informe seu consumo médio diário de água em litros: "))
autonomia=litros/consumo 
print(f"A autonomia do seu reservatório em dias é {autonomia}")
if autonomia <2:
    print("Consumo elevado!")
elif autonomia >2 and autonomia <7:
    print("Consumo moderado!")
elif autonomia >10:
    print("Consumo elevado!")