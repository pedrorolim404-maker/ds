# programa começa sorteando de 0 a 100
# ele az uma pergunta para o usuario
# ola usuario vamos brincar de adivinhar 
# pense em um numero se 0 a 100
# eu pensei em um
# qual voce acha que é
# Se ele errar dar dica se for maior ou menor o numero sorteado

import random

numero_secreto = random.randint(0, 100)

print("Olá usuário, vamos brincar de adivinhar!")
print("Pensei em um número de 0 a 100.")

while True:
    palpite = int(input("Digite seu palpite: "))

    if palpite == numero_secreto:
        print("Parabéns! Você acertou ")
    elif palpite < numero_secreto:
        print("O número é MAIOR que isso.")
    else:
        print("O número é MENOR que isso.")
    
    