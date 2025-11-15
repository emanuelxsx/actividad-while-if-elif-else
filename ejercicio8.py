

si_count = 0
no_count = 0

edad_txt = "1"  

while edad_txt.isdigit() and int(edad_txt) > 0:

    edad_txt = input("Ingresa tu edad (0 o negativo para salir): ").strip()

    if not edad_txt.isdigit():
        print("Edad inválida. Debe ser un número entero.")
        continue

    edad = int(edad_txt)

    if edad <= 0:
        break

   
    respuesta = input("¿Te gusta programar? (sí/no): ").strip().lower()

    if respuesta == "":
        print("Respuesta vacía. No se registrará.")
        continue
    elif respuesta == "sí" or respuesta == "si":
        si_count += 1
    elif respuesta == "no":
        no_count += 1
    else:
        print("Respuesta no válida. Usa 'sí' o 'no'.")
        continue


print("\nResultados de la encuesta:")
print("Respuestas afirmativas:", si_count)
print("Respuestas negativas:", no_count)
