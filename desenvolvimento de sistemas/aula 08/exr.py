contador = 1

while contador <= 20:
    print(f"Dedo número {contador} coletado")
    contador += 1

palavra = ""

while palavra != "Expansão de Domínio":
    palavra = input("Digite uma palavra: ")

print("Treino finalizado!")

soma = 0

while soma <= 100:
    numero = int(input("Digite um número: "))
    soma += numero

print(f"Soma final: {soma}")

senha_correta = "1234"
tentativas = 0

while tentativas < 3:
    senha = input("Digite a senha: ")
    
    if senha == senha_correta:
        print("Pergaminho desbloqueado!")
        break
    else:
        tentativas += 1
        print("Senha incorreta!")

if tentativas == 3:
    print(" O pergaminho explodiu!")

energia = 0

while True:
    valor = int(input("Adicione energia: "))
    energia += valor
    
    print(f"Energia atual: {energia}")
    
    if energia == 7 or energia > 15:
        print(" Ataque finalizado!")
        break

hp_jogador = 50
hp_inimigo = 50

while hp_jogador > 0 and hp_inimigo > 0:
    ataque = int(input("Digite o valor do seu ataque (5 a 10): "))

    if ataque < 5 or ataque > 10:
        print("Ataque inválido! Use um valor entre 5 e 10.")
        continue

    # Jogador ataca
    hp_inimigo -= ataque
    print(f"Você causou {ataque} de dano!")

    if hp_inimigo <= 0:
        break

    # Inimigo ataca
    dano_inimigo = 7
    hp_jogador -= dano_inimigo
    print(f"O inimigo causou {dano_inimigo} de dano!")

    # Status
    print(f"Seu HP: {hp_jogador}")
    print(f"HP do inimigo: {hp_inimigo}")
    print("-" * 20)

# Resultado final
if hp_jogador > 0:
    print("🎉 Você venceu a batalha!")
else:
    print("💀 Você foi derrotado!")