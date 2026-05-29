while True:
    print("\n=== INVENTARIO DE LINK ===")
    print("1. Ver espadas")
    print("2. Ver escudos")
    print("3. Ver poções")
    print("0. Sair")

    opcao = input("EScolha: ")

    print(opcao)

    if opcao == "1":
        print("Espada de Mestre, Espada Kokiri")
    elif opcao == "2":
        print("escudo Hyliano, Escudo deku")  
    elif opcao == "3":
        print("Pocão Vermelha (HP), Poção Verde (MP)") 
    elif opcao == "0": 
        print ("Inventario fechado!")
        break
    else:
        print("Opção invalida!Tente novamente.")