def avaliar_produto(**kwargs):
    notas = list (kwargs.values())

    minimo = min(notas)
    media = sum(notas) / len(kwargs)
    maximo = max(notas)

    return minimo, media, maximo


minimo, media, maximo = avaliar_produto(
    qualidade=9,
    preco=6,
    entrega=8,
    embalagem=7
)

print(minimo, media, maximo)  