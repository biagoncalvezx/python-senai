nome=(input("Oi aluno! Digite seu nome:"))
nota=float(input("Digite sua nota (de 0 a 10):"))
if nota >= 9:
    print("Aprovado! Excelente!")
elif nota >= 7:
    print("Aprovado! Bom!")
elif nota >= 5:
    print("Recuperação! Ruim, se esforce mais!")
elif nota >=3:
    print("Péssimo! Estude mais!")
else:
    print("Reprovado! Foque nos estudos!")