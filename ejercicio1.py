
edad = -1

while edad < 0 or edad > 100:
    entrada = input("Ingresa tu edad: ").strip()

    if entrada.isdigit():
        edad = int(entrada)
    else:
        print("Edad inválida. Escribe un número entero y positivo.")
        continue

    if edad < 0 or edad > 100:
        print("Dato inválido, escribe una edad entre 0 y 100.")



respuesta = ""

while respuesta != "trabaja" and respuesta != "estudia" and respuesta != "no":
    respuesta = input("¿Trabajas o estudias? (trabaja/estudia/no): ").strip().lower()

    if not respuesta.isalpha() or respuesta not in ("trabaja", "estudia", "no"):
        print("Respuesta inválida. Escribe trabaja, estudia o no usando letras.")
        respuesta = ""   
        continue



if edad < 6:
    print("Infante")

elif 6 <= edad <= 17:
    if respuesta == "estudia":
        print("Estudiante escolar")
    else:
        print("Valor no determinado")

elif 18 <= edad <= 25:
    if respuesta == "estudia":
        print("Universitario")
    else:
        print("Valor no determinado")

elif 25 <= edad <= 60:
    if respuesta == "trabaja":
        print("Adulto activo")
    else:
        print("Valor no determinado")

elif edad > 60:
    if respuesta == "no":
        print("Adulto mayor jubilado")
    else:
        print("Valor no determinado")
