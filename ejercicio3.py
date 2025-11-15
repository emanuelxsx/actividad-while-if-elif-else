

restringidos = ["ana", "luis", "carlos"]  

usuario = input("Nombre de usuario: ").strip()
codigo = input("Código numérico: ").strip()


es_numero = codigo.isdigit()

if not es_numero:
    print("Código inválido: debe ser un número.")
else:
    codigo = int(codigo)

    
    if usuario.lower() in restringidos:
        print("Acceso denegado: el usuario está restringido.")
    else:
        
        multiplo_2 = (codigo % 2 == 0)
        termina_7 = (codigo % 10 == 7)

        if multiplo_2 or termina_7:
            print("Acceso permitido. Bienvenido.")
        else:
            print("Acceso denegado: el código no cumple los requisitos.")
