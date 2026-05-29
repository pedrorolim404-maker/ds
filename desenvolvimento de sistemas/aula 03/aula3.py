produto = "Notebook Gamer"
preco_unitario = 4500.00
quantidade = 3

total_bruto = preco_unitario * quantidade

fator_desconto = total_bruto * 0.15
total_liquido = total_bruto - fator_desconto

print("O preço final é:", )

print("--- NOTA FISCAL ---")
print("Produto:", produto)
print("Total Bruto: R$", total_bruto)
print("Desconto Aplicado: R$", fator_desconto)
print("Total a Pagar: R$", total_liquido)

parcelas = 12 
valor_parcela = total_bruto / parcelas

print("\n--- OPÇÃO PARCELADA ---")
print("12x de R$", valor_parcela)

vendas_seg = 1200
vendas_ter = 3400
vendas_qua = 5000

media_vendas = (vendas_seg + vendas_ter + vendas_qua) / 3

print("\nMédia de vendas (3 dias): R$", media_vendas)

recompensa_ussop = 500000000
recompensa_franky = 394000000
total= recompensa_ussop + recompensa_franky
print(" A soma de Berreis é:", total)

forca_base = 5000
forca_dobro = forca_base * 2
print(" O dobro dessa força é:", forca_dobro)

zoro = 100 
garrafas_divididas = zoro // 2
Jinbe = garrafas_divididas
print("Cada um vai receber:", garrafas_divididas, "garrafas")

inimigo1 = 80
inimogo2= 90
inimogo3= 75
media_forca = (inimigo1 + inimogo2 + inimogo3 // 3 )
print(" A força media dos tres é:", media_forca)

viagem = 4850 
horas_total = viagem // 60
print("A hora total é:", horas_total)