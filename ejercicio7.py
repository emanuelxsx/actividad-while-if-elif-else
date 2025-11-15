

monto_txt = input("Monto total de la compra: ").strip()
membresia = input("Tipo de membresía (activa / temporal / ninguna): ").strip().lower()


if monto_txt.replace(".", "", 1).isdigit():
    monto = float(monto_txt)

   
    if monto >= 1000 and membresia == "activa":
        print("Cliente Premium")

    elif monto >= 500 or membresia == "temporal":
        print("Cliente Frecuente")

    else:
        print("Cliente Regular")

else:
    print("Error: el monto ingresado no es válido.")
