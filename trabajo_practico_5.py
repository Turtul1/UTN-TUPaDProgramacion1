import random

def punto1():
    notas = []
    for i in range(10):
        notas.append(int(input(f"Ingrese nota {i+1}: ")))

    print("Lista:", notas)
    print("Promedio:", sum(notas)/len(notas))
    print("Max:", max(notas))
    print("Min:", min(notas))


def punto2():
    productos = []
    for i in range(5):
        productos.append(input(f"Producto {i+1}: "))

    print("Ordenados:", sorted(productos))

    eliminar = input("Producto a eliminar: ")
    if eliminar in productos:
        productos.remove(eliminar)

    print("Lista final:", productos)


def punto3():
    lista = [random.randint(1,100) for _ in range(15)]
    pares = [n for n in lista if n % 2 == 0]
    impares = [n for n in lista if n % 2 != 0]

    print("Lista:", lista)
    print("Pares:", pares, "Cantidad:", len(pares))
    print("Impares:", impares, "Cantidad:", len(impares))


def punto4():
    lista = [1,2,2,3,4,4,5]
    sin_repetidos = list(set(lista))
    print("Sin repetidos:", sin_repetidos)


def punto5():
    lista = ["Ana","Luis","Juan","Marta","Sofia","Pedro","Lucia","Diego"]

    op = input("Agregar o eliminar (a/e): ")
    if op == "a":
        lista.append(input("Nombre: "))
    elif op == "e":
        nombre = input("Nombre a eliminar: ")
        if nombre in lista:
            lista.remove(nombre)

    print("Lista final:", lista)


def punto6():
    lista = [1,2,3,4,5,6,7]
    lista = [lista[-1]] + lista[:-1]
    print("Rotada:", lista)


def punto7():
    temps = []
    for i in range(7):
        min_t = int(input(f"Dia {i+1} min: "))
        max_t = int(input(f"Dia {i+1} max: "))
        temps.append([min_t, max_t])

    prom_min = sum(t[0] for t in temps)/7
    prom_max = sum(t[1] for t in temps)/7

    amplitudes = [t[1]-t[0] for t in temps]
    dia = amplitudes.index(max(amplitudes)) + 1

    print("Prom min:", prom_min)
    print("Prom max:", prom_max)
    print("Mayor amplitud dia:", dia)


def punto8():
    notas = []
    for i in range(5):
        fila = []
        for j in range(3):
            fila.append(int(input(f"Alumno {i+1} materia {j+1}: ")))
        notas.append(fila)

    for i, fila in enumerate(notas):
        print(f"Prom alumno {i+1}:", sum(fila)/3)

    for j in range(3):
        prom = sum(notas[i][j] for i in range(5))/5
        print(f"Prom materia {j+1}:", prom)


def punto9():
    tablero = [["-" for _ in range(3)] for _ in range(3)]

    for turno in range(9):
        for fila in tablero:
            print(fila)

        jugador = "X" if turno % 2 == 0 else "O"
        f = int(input("Fila (0-2): "))
        c = int(input("Col (0-2): "))

        if tablero[f][c] == "-":
            tablero[f][c] = jugador

    print("Final:")
    for fila in tablero:
        print(fila)


def punto10():
    ventas = [[random.randint(10,100) for _ in range(7)] for _ in range(4)]

    for i, prod in enumerate(ventas):
        print(f"Total producto {i+1}:", sum(prod))

    totales_dia = [sum(ventas[i][j] for i in range(4)) for j in range(7)]
    print("Dia con más ventas:", totales_dia.index(max(totales_dia))+1)

    totales_prod = [sum(prod) for prod in ventas]
    print("Producto más vendido:", totales_prod.index(max(totales_prod))+1)


def punto11():
    lista = ["Ana","Luis","Juan","Marta","Sofia","Pedro","Lucia","Diego","Carlos","Elena"]

    nombre = input("Buscar: ")
    if nombre in lista:
        print("Está en posición:", lista.index(nombre))
    else:
        print("No está")


def punto12():
    lista = []
    for i in range(8):
        lista.append(int(input("Numero: ")))

    print("Original:", lista)
    print("Asc:", sorted(lista))
    print("Desc:", sorted(lista, reverse=True))


def punto13():
    puntajes = [450,1200,875,990,300,1500,640]

    print("Max:", max(puntajes))
    print("Min:", min(puntajes))

    ranking = sorted(puntajes, reverse=True)
    print("Ranking:", ranking)

    print("Posición de 990:", ranking.index(990)+1)


while True:
    print("\nMENU")
    print("1-13 puntos | 0 salir")
    op = input("Elegir: ")

    if op == "1": punto1()
    elif op == "2": punto2()
    elif op == "3": punto3()
    elif op == "4": punto4()
    elif op == "5": punto5()
    elif op == "6": punto6()
    elif op == "7": punto7()
    elif op == "8": punto8()
    elif op == "9": punto9()
    elif op == "10": punto10()
    elif op == "11": punto11()
    elif op == "12": punto12()
    elif op == "13": punto13()
    elif op == "0": break