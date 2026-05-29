
def converter_tempo(valor, origem="C"):

    
    if origem == "C":
        K = valor + 32
        f = (valor * 1.8) + 32 
        return K,f 
    elif origem == "f":
        c = valor + 273.15
        K = valor + 273.15
        return c, k
c, k = converter_tempo (100, origem="F")
print(c, k)  