while True:
    entrada = input("Quantas rupees quer gastar? ")

    if entrada.isdigit() and int(entrada) > 0:
        rupees = int(entrada)
        print(f"Você gastou {rupees} rupees!")
        break
    else:
        print("Valor invalido! Digite um numero positivo.")
 
 