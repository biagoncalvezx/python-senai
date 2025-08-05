media=0
avaliação={}
for i in range(3):
    aluno=str(input('Digite o nome do aluno: '))
    nota=float(input('Digite a nota do aluno: '))
    media+=nota
    avaliação[aluno]=nota
for chave,valor in avaliação.items():
    print(f'Nome do aluno: {chave} Nota registrada: {valor}')
print(f'A média dos alunos é: {media/3}')
