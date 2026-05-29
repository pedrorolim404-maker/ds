carga_atual = 0
limite_seguranca = 100
taxa_carregamento = 15

print("--- INICIANDO CARREGAMENTO DA BATERIA ---")

while carga_atual < limite_seguranca:
    print(f"Status: {carga_atual}% ... Carregando... ")

    carga_atual = carga_atual + taxa_carregamento

    if carga_atual > 100:
        carga_atual = 100

print(f"Status Final: {carga_atual}%")
print("--- CARGA COMPLETA. SISTEMA SEGURO. ---")

opcao = ""
while opcao.lower() != "sair":
    opcao = input("\nDigite algo (ou 'sair' para finalizar): ")
    print(f"Tu digitaste: {opcao}")
