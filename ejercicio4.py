

nombres = []
texto = ""  

while texto != "fin":
    texto = input("Nombre (fin para terminar): ").strip()

 
    if texto == "":
        continue

    if texto != "fin".lower():
        nombres.append(texto)

print("\nTotal de nombres ingresados:", len(nombres))

repetidos = []
for n in nombres:
    if nombres.count(n) > 1 and n not in repetidos:
        repetidos.append(n)


if len(repetidos) == 0:
    print("No hay nombres repetidos.")
else:
    print("Nombres repetidos:")
    for r in repetidos:
        print(" -", r)
