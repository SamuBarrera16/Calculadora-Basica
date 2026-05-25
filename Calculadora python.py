def calculadora():
    num1 = int(input("Ingrese el primer numero: "))
    num2 = int(input("Ingrese el segundo numero: "))

    print("Elija que desea hacer: ")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")

    opcion = int(input("Ingrese el numero de la operacion que desea realizar: "))

    if opcion == 1:
        resultado = num1 + num2
        print("El resultado de la suma es: ", resultado)

    elif opcion == 2:
        resultado = num1 - num2
        print("El resultado de la resta es: ", resultado)

    elif opcion == 3:
        resultado = num1 * num2
        print("El resultado de la multiplicacion es: ", resultado)

    elif opcion == 4:
        resultado = num1 / num2
        print("El resultado de la division es: ", resultado)
calculadora()