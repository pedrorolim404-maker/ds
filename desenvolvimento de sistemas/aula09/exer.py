import random

vida = 100
passos = 0

while vida > 0:
    passos += 1
    encontro = random.choice(["nada", "nada", "diamante", "creeper"])

    if encontro == "creeper":
        print(f"Passo {passos}: CREEPER! Fugindo! ") 
    break
    elif encontro == "diamnate":
        print(f"Passos {passos}: Diamante encontrado" )
    else:
       print(f"Exploração encerrada apos {passos} passos.")

itens = ["madeira", "pedra", "lixo", "ferro", "lixo", "diamante"]
indice = 0

while indice < len(itens):
      item = itens[indice]

if item == "lixo":
      continue
print(f"Item coletado: {item}")
