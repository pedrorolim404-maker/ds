diamantes = 0
energia = 100

while energia > 0:
    diamantes += 1
    energia -= 20
    print(f"Diamantes {diamantes} minerado! Energia restante {energia}")

print(f"\nTotal: {diamantes} diamantes minerados!")
