
def programa1():
    print("Hola Mundo!")

def programa2():
    nombre = input("¿Cuál es tu nombre? ")
    print(f"Hola, {nombre}! Como estas?")

def programa3():
    nombre = input("Por favor ingrese su nombre: ")
    apellido = input("Por favor ingrese su apellido: ")
    edad = int(input("Por favor ingrese su edad: "))
    residencia = input("Por favor ingrese su residencia: ")
    print (f"Soy {nombre} {apellido} Tengo {edad} años y vivo en {residencia}.")

def programa4():
    radio = float(input("Ingrese el radio del círculo: "))
    area = 3.1416 * radio ** 2
    perimetro = 2 * 3.1416 * radio
    print(f"El área del círculo es: {area:.2f}")
    print(f"El perímetro del círculo es: {perimetro:.2f}")

def programa5():
    segundos = int(input("Ingrese el número de segundos: "))
    horas = segundos // 3600
    print(f"El número de horas es: {horas}")


def programa6():
    numero = int(input("Ingrese un número: "))
    tabla1 = numero * 1
    tabla2 = numero * 2
    tabla3 = numero * 3
    tabla4 = numero * 4
    tabla5 = numero * 5
    tabla6 = numero * 6
    tabla7 = numero * 7
    tabla8 = numero * 8
    tabla9 = numero * 9
    tabla10 = numero * 10
    print(f"La tabla de multiplicar del {numero} es:" )
    print(f"Tabla del 1: {tabla1}")
    print(f"Tabla del 2: {tabla2}")
    print(f"Tabla del 3: {tabla3}")
    print(f"Tabla del 4: {tabla4}")
    print(f"Tabla del 5: {tabla5}")
    print(f"Tabla del 6: {tabla6}")
    print(f"Tabla del 7: {tabla7}")
    print(f"Tabla del 8: {tabla8}")
    print(f"Tabla del 9: {tabla9}")
    print(f"Tabla del 10: {tabla10}")

def programa7():
    numero1 = int(input("Ingrese el primer número entero distinto del 0: "))
    numero2 = int(input("Ingrese el segundo número entero distinto del 0: "))
    suma = numero1 + numero2
    resta = numero1 - numero2
    multiplicacion = numero1 * numero2
    division = numero1 / numero2
    print(f"La suma de {numero1} y {numero2} es: {suma}")
    print(f"La resta de {numero1} y {numero2} es: {resta}")
    print(f"La multiplicación de {numero1} y {numero2} es: {multiplicacion}")
    print(f"La división de {numero1} y {numero2} es: {division}")


def programa8():
    altura = float(input("Ingrese su altura en centimetros: "))
    peso = float(input("Ingrese su peso en kilogramos: "))
    imc = peso / ((altura / 100) ** 2)
    print(f"Su índice de masa corporal (IMC) es: {imc}")

def programa9():
    celcius = float(input("Ingrese la temperatura en grados Celsius: "))
    fahrenheit = (celcius * 9/5) + 32
    print(f"{celcius} grados Celsius son {fahrenheit} grados Fahrenheit.")

def programa10():
    numero1 = int(input("Ingrese el primer número entero: "))
    numero2 = int(input("Ingrese el segundo número entero: "))
    numero3 = int(input("Ingrese el tercer número entero: "))
    promedio = (numero1 + numero2 + numero3) / 3   
    print(f"El promedio de los números {numero1}, {numero2} y {numero3} es: {promedio}")



while True:
    print("Elegí qué programa ejecutar:")
    print("1  - Programa 1")
    print("2  - Programa 2")
    print("3  - Programa 3")
    print("4  - Programa 4")
    print("5  - Programa 5")
    print("6  - Programa 6")
    print("7  - Programa 7")
    print("8  - Programa 8")
    print("9  - Programa 9")
    print("10 - Programa 10")
    print("0  - Salir")

    opcion = input("Programa: ")

    if opcion == "1":
        programa1()
    elif opcion == "2":
        programa2()
    elif opcion == "3":
        programa3()
    elif opcion == "4":
        programa4()
    elif opcion == "5":
        programa5()
    elif opcion == "6":
        programa6()
    elif opcion == "7":
        programa7()
    elif opcion == "8":
        programa8()
    elif opcion == "9":
        programa9()
    elif opcion == "10":
        programa10()
    elif opcion == "0":
        print("Fin del programa")
        break
    else:
        print("Opción inválida")