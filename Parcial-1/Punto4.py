while True:
    try:
        # Pedir los números
        num1 = int(input("Ingrese el primer número entero: "))
        num2 = int(input("Ingrese el segundo número entero: "))

        # Realizar la división
        resultado = num1 / num2
        print("Resultado de la división:", resultado)

        break  # Sale del ciclo si todo salió bien
    except ValueError:
        print("Error: Debe ingresar números enteros. Intente nuevamente.\n")
    except ZeroDivisionError:
        print("Error: No se puede dividir entre cero. Intente nuevamente.\n")