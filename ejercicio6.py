

a_in = input("Número 1: ").strip()
b_in = input("Número 2: ").strip()
c_in = input("Número 3: ").strip()


if a_in.lstrip("-").isdigit() and b_in.lstrip("-").isdigit() and c_in.lstrip("-").isdigit():
    a = int(a_in)
    b = int(b_in)
    c = int(c_in)


    
    if a > 0 and b > 0 and c > 0:
        print("Los tres números son positivos.")


    elif a < 0 or b < 0 or c < 0:
        print("Hay al menos un número negativo.")


    elif (a == 0 and b != 0 and c != 0) or \
         (b == 0 and a != 0 and c != 0) or \
         (c == 0 and a != 0 and b != 0):
        print("Exactamente uno de los números es cero.")


    else:
        print("No se cumple ninguna de las condiciones específicas.")

else:
    print("Debes ingresar solo números enteros.")
