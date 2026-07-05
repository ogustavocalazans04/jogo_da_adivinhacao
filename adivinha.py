from random import randint

sorteado = randint(1, 10)

vidas = 3

while True:
    palpite = int(input('Digite um número: '))
    
    if palpite == sorteado:
        print('Acertou!')
        break

    if palpite < sorteado:
        print('Muito baixo.')
    elif palpite > sorteado:
        print('Muito alto')

    vidas = vidas -1
    if vidas == 0:
        print('Você perdeu!')
        break