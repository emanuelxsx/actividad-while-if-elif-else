
edad = -1


while edad < 0 or edad > 100:
    entrada = input("Ingresa tu edad: ").strip()

    if not entrada.isdigit():
        print("Edad inválida. Escribe un número entero (sin letras).")
        continue

    edad = int(entrada)

    if edad < 0 or edad > 100:
        print("Edad no razonable. Escribe una edad entre 0 y 100.")


if edad < 18:
    print("No puedes conducir")
else:

    licencia = ""
    while licencia != "si" and licencia != "no":
        licencia = input("¿Tienes licencia? (si/no): ").strip().lower()

        if not licencia.isalpha() or licencia not in ("si", "no"):
            print("Respuesta inválida para la licencia. Escribe 'si' o 'no' usando letras.")
            licencia = ""   
    if licencia == "no":
        print("No puedes conducir")
    else:
      
        opcion = ""

        while opcion not in ("1", "2", "3"):
            print("Opciones de vehículo:")
            print("1. Vehículo propio")
            print("2. Vehículo a préstamo autorizado")
            print("3. No posee vehículo")

            opcion = input("Escribe la opción con 1/2/3: ").strip()

            if not opcion.isdigit() or opcion not in ("1", "2", "3"):
                print("Opción inválida. Escribe 1, 2 o 3.")
                opcion = ""  

        
        if opcion in ("1", "2"):
            print("Puedes conducir")
        else:
            print("No puedes conducir")
