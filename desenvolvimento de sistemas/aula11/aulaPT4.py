rupees = 300

while True:
    print(f"\n=== LOJA DA VILA KAKIRIKO === (Rupees: {rupees})")
    print("1. Poção Vermelha - 50 rupees")
    print("2. Arco e Flechas - 150 rupees")
    print("3. Bomba - 30 rupees")
    print("0. Sair da loja")

    opcao = input("Escolha: ")

    if opcao =="1":
        if rupees >= 50:
            rupees -= 50
            print("poção Vermelha comprada!")
        else:
            print("Rupees insulficientes")
    elif opcao == "3":
        if rupees >= 30:
            rupees -= 30
            print("Bomba comprada")
        else:
            print("Rupees insuficientes")
    elif opcao == "0":
        print(f"Saindo da loja. Rupees restantes: {rupees}")
    else:
        print("Opção não é valida")