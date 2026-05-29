nome_piloto = "Tony Stark"
codinome = "Iron Man"
filiacao = "vingadores"

versao_armadura = 85
municao_repulsor = 500

nivel_bateria = 98.5
consumo_por_minuto = 2.5

sistemas_online = True
sistemas_dectada = False

print("--- INICIANDO J.A.R.V.I.S ---")
print("Bem-vindo,", nome_piloto)
print("Armadura Ativa: Mark", versao_armadura)

print("\n[DIAGNOSTICO DE MEMORIA]")
print(" Variavel 'Bateria' é do tipo:", type(nivel_bateria))
print("Variavel 'oline' é do tipo:", type(sistemas_online))

tempo_voo_restante = nivel_bateria / consumo_por_minuto

print("\n[ESTIMATIVA TÁTICA]")
print("Tempo de voo disponíveis:", tempo_voo_restante, "minutos")

print("\n>> ALERTA: DISPARANDO UNI-BEM <<<")

nivel_bateria = nivel_bateria - 15.5
municao_repulsor = municao_repulsor - 50

print("Status Pós-combate:")
print("Bateria:", nivel_bateria, "%")
print("Munição:", municao_repulsor, "unidades")