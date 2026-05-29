cargo = input("Cargo(Admin/User/Guest): ").capitalize()
tentativas = int(input("Tentativas de login hoje: "))
sistema_ativo = True

if cargo == "Admin" and tentativas < 5:
    print("\n[ACESSO TOTAL CONCEDIDO]")
elif cargo == "User" or cargo == "Admin":
    print("\n[ACESSO REGISTRADO CONCEDIDO]")
else:
    print("\n[ACESSO NEGADO]")

print("\n--- CONFIGURAÇÕES DE PERFIL ---")
match cargo:
    case "Admin":
        print("Painel: Editar, Apagar, Criar.")
    case "User":
        print("Painel: Visualizar, Editar, Próprio.")
    case _:
        print("Cargo não identificado no sistema.")

