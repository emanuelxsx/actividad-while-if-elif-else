

usuario_correcto = "emanuelbello"
clave_correcta = "1234"

intentos = 0

while intentos < 3:
    print("\nIntento", intentos + 1)
    usuario = input("Usuario: ").strip()
    clave = input("Contraseña: ").strip()

 
    if usuario == "" and clave == "":
        print("Campos vacíos. Este intento no se cuenta.")
        continue


    if usuario != usuario_correcto and clave != clave_correcta:
        print("Usuario y contraseña incorrectos.")
    elif usuario != usuario_correcto:
        print("Usuario incorrecto.")
    elif clave != clave_correcta:
        print("Contraseña incorrecta.")
    else:
        print("\nInicio de sesión exitoso. ¡Bienvenido!")
        break

    intentos += 1

if intentos == 3:
    print("\nHas alcanzado el número máximo de intentos.")
