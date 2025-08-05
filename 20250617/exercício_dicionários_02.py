lista={}
for i in range (3):
    fruta=str(input('Digite o nome da fruta: '))
    preço=float(input('Digite o preço por kg: '))
    lista[fruta]=preço
for chave, valor in lista.items():
    print(f'O {chave} custa R$ {valor}')
