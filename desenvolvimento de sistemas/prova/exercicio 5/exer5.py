valor_produto = float(input("Qual é o valor do seu produto ?:"))
per_desconto = int(input("Qual é o percentual de desconto ?: "))
desconto = valor_produto / 100 * per_desconto
preco_final = valor_produto - desconto

print(f"Esse é o preço do seu desconto {desconto:.0f}%")
print(f"Esswe é seu preço final {preco_final:.0f}")