# x = 0
# while x < 3:
#     x += 1
#     print()

y = 1
while y < 1:
    y+= 1
    print(f"Bloco {y} colocado")


coração = 20
while coração >+ 0:
    coração -= 3
    print(f"Vida atual {coração}")

if coração <= 0:
    print("")

esmeraldas = 100

while esmeraldas >= 15:
    print(f"Você tem {esmeraldas} esmeraldas.")
    
    escolha = input("Deseja comprar um item por 15 esmeraldas? (s/n): ")
    
    if escolha == "s":
        esmeraldas -= 15
        print("Item comprado com sucesso!")
    elif escolha == "n":
        print("Você decidiu parar de comprar.")
        break
    else:
        print("Opção inválida. Tente novamente.")

print(f"Fim da loja! Saldo final: {esmeraldas} esmeraldas.")

import random

sorteBlocos = random.choice(["Ferro", "pedra", "ouro", "diamante"])

mineração = 0
escava