print("Menú de ejercicios:")
print("1. Mayor de edad")
print("2. Aprobado o Desaprobado")
print("3. Validar número par")
print("4. Categorías de edad")
print("5. Longitud de contraseña")
print("6. Consumo eléctrico")
print("7. Vocal final")
print("8. Transformar nombre")
print("9. Escala de Richter")
print("10. Estaciones del año")

opcion = input("Seleccione una opción (1-10): ")

if opcion == "1":
    edad = int(input("Ingrese su edad: "))
    if edad >= 18:
        print("Es mayor de edad")

elif opcion == "2":
    nota = float(input("Ingrese su nota: "))
    if nota >= 6:
        print("Aprobado")
    else:
        print("Desaprobado")

elif opcion == "3":
    num = int(input("Ingrese un número par: "))
    if num % 2 == 0:
        print("Ha ingresado un número par")
    else:
        print("Por favor, ingrese un número par")

elif opcion == "4":
    edad = int(input("Ingrese su edad: "))
    if edad < 12:
        print("Niño/a")
    elif 12 <= edad < 18:
        print("Adolescente")
    elif 18 <= edad < 30:
        print("Adulto/a joven")
    else:
        print("Adulto/a")

elif opcion == "5":
    clave = input("Ingrese una contraseña: ")
    if 8 <= len(clave) <= 14:
        print("Ha ingresado una contraseña correcta")
    else:
        print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")

elif opcion == "6":
    kwh = float(input("Ingrese el consumo mensual en kWh: "))
    if kwh < 150:
        print("Consumo bajo")
    elif 150 <= kwh <= 300:
        print("Consumo medio")
    else:
        print("Consumo alto")
    if kwh > 500:
        print("Considere medidas de ahorro energético")

elif opcion == "7":
    frase = input("Ingrese una frase o palabra: ")
    if frase.lower().endswith(('a', 'e', 'i', 'o', 'u')):
        print(frase + "!")
    else:
        print(frase)

elif opcion == "8":
    nombre = input("Ingrese su nombre: ")
    print("1. Mayúsculas\n2. Minúsculas\n3. Capitalizado")
    modo = input("Elija una opción (1, 2 o 3): ")
    if modo == "1":
        print(nombre.upper())
    elif modo == "2":
        print(nombre.lower())
    elif modo == "3":
        print(nombre.title())

elif opcion == "9":
    m = float(input("Ingrese la magnitud del terremoto: "))
    if m < 3:
        print("Muy leve")
    elif 3 <= m < 4:
        print("Leve")
    elif 4 <= m < 5:
        print("Moderado")
    elif 5 <= m < 6:
        print("Fuerte")
    elif 6 <= m < 7:
        print("Muy Fuerte")
    else:
        print("Extremo")

elif opcion == "10":
    h = input("Hemisferio (N/S): ").upper()
    m = int(input("Mes (1-12): "))
    d = int(input("Día (1-31): "))
    
    fecha = m * 100 + d
    
    if 321 <= fecha <= 620:
        est = "Primavera" if h == "N" else "Otoño"
    elif 621 <= fecha <= 920:
        est = "Verano" if h == "N" else "Invierno"
    elif 921 <= fecha <= 1220:
        est = "Otoño" if h == "N" else "Primavera"
    else:
        est = "Invierno" if h == "N" else "Verano"
    
    print(f"Se encuentra en: {est}")