print("--- MENÚ DE EJERCICIOS (BLOQUE 2) ---")
print("1. Caja del Kiosco")
print("2. Acceso al Campus y Menú Seguro")
print("3. Agenda de Turnos (Sin Listas)")
print("4. Escape Room: La Bóveda")
print("5. La Arena del Gladiador")

opcion_menu = input("Seleccione el ejercicio a ejecutar (1-5): ")

if opcion_menu == "1":
    nombre = ""
    while nombre == "" or not nombre.isalpha():
        nombre = input("Nombre del cliente: ")
        if not nombre.isalpha():
            print("Error: Solo letras.")

    cant_prod = ""
    while not cant_prod.isdigit() or int(cant_prod) <= 0:
        cant_prod = input("Cantidad de productos: ")
        if not cant_prod.isdigit() or int(cant_prod) <= 0:
            print("Error: Ingrese un número positivo.")
    
    cant_prod = int(cant_prod)
    total_sin = 0
    total_con = 0

    for i in range(1, cant_prod + 1):
        precio = ""
        while not precio.isdigit():
            precio = input(f"Producto {i} - Precio: ")
        
        desc = ""
        while desc not in ["s", "n"]:
            desc = input("¿Tiene descuento (S/N)?: ").lower()
        
        p = int(precio)
        total_sin += p
        if desc == "s":
            total_con += p * 0.9
        else:
            total_con += p

    ahorro = total_sin - total_con
    promedio = total_con / cant_prod
    
    print(f"Cliente: {nombre}")
    print(f"Total sin descuentos: ${total_sin}")
    print(f"Total con descuentos: ${total_con:.2f}")
    print(f"Ahorro: ${ahorro:.2f}")
    print(f"Promedio por producto: ${promedio:.2f}")

elif opcion_menu == "2":
    u_admin = "alumno"
    c_admin = "python123"
    intentos = 0
    acceso = False

    while intentos < 3 and not acceso:
        intentos += 1
        u = input(f"Intento {intentos}/3 - Usuario: ")
        c = input("Clave: ")
        if u == u_admin and c == c_admin:
            acceso = True
            print("Acceso concedido.")
        else:
            print("Error: credenciales inválidas.")

    if not acceso:
        print("Cuenta bloqueada.")
    else:
        op = ""
        while op != "4":
            print("\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
            op = input("Opción: ")
            if not op.isdigit():
                print("Error: ingrese un número válido.")
            elif op == "1":
                print("Inscripto")
            elif op == "2":
                n_c = input("Nueva clave: ")
                if len(n_c) < 6:
                    print("Error: mínimo 6 caracteres.")
                else:
                    conf = input("Confirme clave: ")
                    if n_c == conf:
                        c_admin = n_c
                        print("Clave cambiada.")
                    else:
                        print("No coinciden.")
            elif op == "3":
                print("¡El éxito es la suma de pequeños esfuerzos diarios!")
            elif op == "4":
                print("Saliendo...")
            else:
                print("Error: opción fuera de rango.")

elif opcion_menu == "3":
    operador = ""
    while not operador.isalpha():
        operador = input("Nombre del operador: ")
    
    l1 = l2 = l3 = l4 = ""
    m1 = m2 = m3 = ""
    
    salir = False
    while not salir:
        print("\n1. Reservar 2. Cancelar 3. Ver Agenda 4. Resumen 5. Cerrar")
        op = input("Acción: ")
        
        if op == "1":
            dia = input("Día (1=Lunes, 2=Martes): ")
            p = ""
            while not p.isalpha():
                p = input("Nombre paciente: ")
            
            if dia == "1":
                if p in [l1, l2, l3, l4]: print("Ya existe.")
                elif l1 == "": l1 = p
                elif l2 == "": l2 = p
                elif l3 == "": l3 = p
                elif l4 == "": l4 = p
                else: print("Lunes lleno.")
            elif dia == "2":
                if p in [m1, m2, m3]: print("Ya existe.")
                elif m1 == "": m1 = p
                elif m2 == "": m2 = p
                elif m3 == "": m3 = p
                else: print("Martes lleno.")
                
        elif op == "2":
            dia = input("Día (1=Lunes, 2=Martes): ")
            p = input("Nombre a cancelar: ")
            if dia == "1":
                if l1 == p: l1 = ""
                elif l2 == p: l2 = ""
                elif l3 == p: l3 = ""
                elif l4 == p: l4 = ""
            elif dia == "2":
                if m1 == p: m1 = ""
                elif m2 == p: m2 = ""
                elif m3 == p: m3 = ""

        elif op == "3":
            dia = input("Día (1 o 2): ")
            if dia == "1":
                print(f"1: {l1 if l1 else '(libre)'}\n2: {l2 if l2 else '(libre)'}\n3: {l3 if l3 else '(libre)'}\n4: {l4 if l4 else '(libre)'}")
            else:
                print(f"1: {m1 if m1 else '(libre)'}\n2: {m2 if m2 else '(libre)'}\n3: {m3 if m3 else '(libre)'}")

        elif op == "4":
            cl = (1 if l1 else 0) + (1 if l2 else 0) + (1 if l3 else 0) + (1 if l4 else 0)
            cm = (1 if m1 else 0) + (1 if m2 else 0) + (1 if m3 else 0)
            print(f"Lunes: {cl} ocupados, {4-cl} libres.")
            print(f"Martes: {cm} ocupados, {3-cm} libres.")
            if cl > cm: print("Día con más turnos: Lunes")
            elif cm > cl: print("Día con más turnos: Martes")
            else: print("Empate.")

        elif op == "5":
            salir = True

elif opcion_menu == "4":
    nombre = ""
    while not nombre.isalpha():
        nombre = input("Nombre del agente: ")
    
    energia, tiempo, cerraduras = 100, 12, 0
    alarma = False
    codigo_parcial = ""
    forzar_seguidas = 0
    
    while energia > 0 and tiempo > 0 and cerraduras < 3 and not (alarma and tiempo <= 3):
        print(f"\nE:{energia} T:{tiempo} C:{cerraduras} Alarma:{alarma}")
        op = input("1. Forzar 2. Hackear 3. Descansar: ")
        
        if op == "1":
            forzar_seguidas += 1
            energia -= 20
            tiempo -= 2
            if forzar_seguidas == 3:
                alarma = True
                print("¡Cerradura trabada! Alarma activa.")
            else:
                if energia < 40:
                    r = ""
                    while r not in ["1", "2", "3"]: r = input("Riesgo! Elija 1-3: ")
                    if r == "3": alarma = True
                if not alarma:
                    cerraduras += 1
                    print("Cerradura abierta.")
        
        elif op == "2":
            forzar_seguidas = 0
            energia -= 10
            tiempo -= 3
            for i in range(4):
                print("Hackeando...")
                codigo_parcial += "A"
            if len(codigo_parcial) >= 8 and cerraduras < 3:
                cerraduras += 1
                print("Hackeo exitoso: Cerradura abierta.")
                
        elif op == "3":
            forzar_seguidas = 0
            recupera = 15
            if alarma: energia -= 10
            energia = min(100, energia + recupera)
            tiempo -= 1
            print("Descansando...")

    if cerraduras == 3: print("¡VICTORIA!")
    elif alarma and tiempo <= 3: print("BLOQUEO POR ALARMA - DERROTA")
    else: print("AGOTADO - DERROTA")

elif opcion_menu == "5":
    gladiador = ""
    while gladiador == "" or not gladiador.isalpha():
        gladiador = input("Nombre del Gladiador: ")
        if not gladiador.isalpha(): print("Error: Solo se permiten letras.")
        
    hp_g, hp_e, pociones = 100, 100, 3
    at_pesado, at_e = 15, 12
    
    while hp_g > 0 and hp_e > 0:
        print(f"\n{gladiador} (HP: {hp_g}) vs Enemigo (HP: {hp_e}) | Pociones: {pociones}")
        op = ""
        while op not in ["1", "2", "3"]:
            op = input("1. Ataque Pesado 2. Ráfaga Veloz 3. Curar: ")
            if not op.isdigit(): print("Error: Ingrese un número válido.")

        if op == "1":
            danio = float(at_pesado)
            if hp_e < 20:
                danio *= 1.5
                print("¡GOLPE CRÍTICO!")
            hp_e -= danio
            print(f"¡Atacaste por {danio} puntos!")
        elif op == "2":
            print(">> ¡Inicias ráfaga!")
            for _ in range(3):
                hp_e -= 5
                print("> Golpe conectado por 5 de daño")
        elif op == "3":
            if pociones > 0:
                hp_g += 30
                pociones -= 1
                print("Te has curado.")
            else:
                print("¡No quedan pociones! Pierdes el turno.")
        
        if hp_e > 0:
            hp_g -= at_e
            print(f">> ¡El enemigo contraataca por {at_e} puntos!")

    if hp_g > 0: print(f"¡VICTORIA! {gladiador} ha ganado.")
    else: print("DERROTA. Has caído en combate.")