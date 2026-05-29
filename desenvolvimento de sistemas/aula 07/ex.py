lanternas = input("Tens lartena (sim ou não) ?:")
coragem = input("tens coragem (sim ou não) ?: ")

if lanternas ==  "sim" and coragem == "sim":
        print("Acesso ao mundo invertido concedido !")
else:
        print("Você não pode entrar no mundo invertido")

personagem = input("Digite o nome do personagem: ")

match personagem:
    case "Eleven":
        print("Poderes Psíquicos")
    case "Dustin":
        print("Especialista em Rádio")
    case "Steve":
        print("O Babá")
    case _:
        print("Personagem desconhecido")        

nivel_cansaco = int(input("Qual o nível de cansaço (0-100)? "))
fome = input("Está com fome? (True/False): ") == "True"

if nivel_cansaco > 80 or fome:
    print("Poderes desativados")

canal = int(input("Escolha o canal (número): "))

match canal:
    case 1:
        print("Sintonizado na Rússia")
    case 2:
        print("Sintonizado no Shopping")
    case _:
        print("Apenas ruído...")

arma = input("Tem uma arma? : ") == "True"
municao = input("Tem munição? : ") == "True"
perto_saida = input("Está perto da saída? : ") == "True"

if (arma and municao) or perto_saida:
    print("Hopper sobreviveu!")
else:
    print("Hopper não sobreviveu...")

musica = input("Qual é a música favorita? ")
walkman_ligado = input("O Walkman está ligado? : ") == "True"
max_em_transe = input("A Max está em transe? : ") == "True"

if max_em_transe and walkman_ligado and musica == "Running Up That Hill":
    print("Ela escapou do Vecna!")
elif max_em_transe and not walkman_ligado:
    print("Corra, Lucas! Ligue o rádio!")
else:
    print("Tudo calmo em Hawkins por enquanto...")