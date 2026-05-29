def criar_playlist(nome_playlist, *musicas):
    Total= len(*musicas)
    print(f"#Plalist: {nome_playlist}")
    for i, musica in enumerate(musicas, start=1):
        print(f"{i}. {musica}")
    return Total
    
total_m = criar_playlist("Viagem SP", "God neithg", "Nois que ta",)
print(f"Total:{total_m}")