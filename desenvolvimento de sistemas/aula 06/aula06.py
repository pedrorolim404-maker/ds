# print("=== ANÁLISE DE RISCO v2.0 ===")
# ''
# salario = float(input("Informe o salário mensal: R$ "))
# idade = int(input("Informe a idade: "))
# score_serasa = int(input("Informe o Score de crédito (0-1000): "))

# if salario < 1500:
#     print("\nSTATUS: REPROVADO")
#     print("Motivo: Renda mínima insuficiente.")

# elif score_serasa < 300:
#     print("\nSTATUS: EM ANÁLISE HUMANA")
#     print("Motivo: Histórico de crédito baixo.")

# elif idade < 18:
#     print("\nSTATUS: REPROVADO")
#     print("Motivo: Cliente menor de idade.")

# else:
#     print("\nSTATUS: APROVADO COM SUCESSO!")
#     limite = salario * 0.3
#     print(f"Seu limite inicial será de R$ {limite:.2f}")

# print("\nObrigado por utilizar o nosso sistema.")

# caracteristica = input("Digite sua característica principal (Coragem, Ambição ou Inteligência): ")

# if caracteristica.lower() == "coragem":
#     print("Grifinória")
# elif caracteristica.lower() == "ambição" or caracteristica.lower() == "ambicao":
#     print("Sonserina")
# elif caracteristica.lower() == "inteligência" or caracteristica.lower() == "inteligencia":
#     print("Corvinal")
# else :
#     print("Condição invalida")

#     idade = input("Qual é sua idade ?:")

#     if idade >= 11:
#         print("Bem-vindo a Hogwarts !")
#     else :
#         print("Aguarde pela sua carta no proximo ano")

# acompanhado = input("O aluno esta acompanhado de um professor ?: ")
# if acompanhado == "Não":
#     print("Acesso proibido à floresta! ")

# nv_concentração = int(input("Qual é o seu nivel de concetraçaõ (0-100) ?:"))
# if nv_concentração > 80:
#     print("Expelliarmus Perfeito!")
# elif nv_concentração < 50 and 80:
#     print("Feitiço fraco, tente novamente")
# elif nv_concentração < 50:
#     print("A varinha falhou ! ")

pocao = input("Qual é a cor da sua poção ? : ")
if pocao == "verde":
        print("Cura completa")
elif pocao == "Azul":
        print("Poção de ivisibilidade")
elif pocao == "Vermelho":
        print("Poção Explosiva")
else:
        print("Mistura Desconhecida")

t_deprova = int(input("Em quanto tempo você faz a prova (segundos) ?: "))
criaturas = int(input("Quantas ciraturas derrotou ?: "))

if t_deprova == 300 and criaturas < 5:
    print("--- Trofeu ouro ---")
elif t_deprova < 300 or criaturas < 5:
    print("--- Trofeu prata ---")
else:
    print("Certificado de Participação")  