def ficha_ninja(nome, vila, rank="Genin"):
    print(f"Ninja: {nome}")
    print(f"Vila: {vila}")
    print(f"Rank: {rank}")
    print("---")

ficha_ninja("Naruto", "Vila da Folha")
ficha_ninja("Kakashi", "Vila da Folha", "Jonin")

print("--------------------------------")

def justsu(nome, tipo, dano):
    print(f"{nome}, ({tipo}, - Dano: {dano})")

justsu("Rasengan", "Vento", 500)

justsu(dano=800, nome="chidari", tipo="Raio")

print("--------------------------------")

def analisar_combo(ataques):

    total = sum(ataques)
    media = total / len(ataques)
    maior = max(ataques)
    return total, media, maior

combo = [200, 350, 400]
total, media, maior = analisar_combo(combo)


print(f"Dano total: {total}")
print(f"Dano médio: {media}")
print(f"Maior golpe: {maior}")

print("--------------------------------")


def invocar_clones(*nomes):
    print(f"Kage Bunshin no Jutsu! {len(nomes)} clones invocados:")
    for i, nome in enumerate(nomes, start=1):
        print(f"  Clone {i}: {nome}")


invocar_clones("Naruto A", "Naruto B")
invocar_clones("Naruto A", "Naruto B", "Naruto c", "Naruto D", "Naruto E")

print("--------------------------------")


vila = "Vila da Folha"  

def missao():
    
    rank = "Missão Rank A"  
    print(f"Vila: {vila}")      
    print(f"Tipo: {rank}")      

missao()
print(f"Vila: {vila}")  
