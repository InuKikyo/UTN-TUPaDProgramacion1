#Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”
#Contexto: Hay 2 días de atención: Lunes y Martes. Cada día tiene cupos fijos:
#• Lunes: 4 turnos
#• Martes: 3 turnos
#Reglas
#1. Pedir nombre del operador (solo letras).
#2. Menú repetitivo hasta salir:
#1. Reservar turno
#2. Cancelar turno (por nombre)
#3. Ver agenda del día
#4. Ver resumen general
#5. Cerrar sistema
#3. Reservar:
#o Elegir día (1=Lunes, 2=Martes).
#o Pedir nombre del paciente (solo letras).
#o Verificar que no esté repetido en ese día (comparando con las variables ya cargadas).
#o Guardar en el primer espacio libre (ej. lunes1, lunes2…).
#4. Cancelar:
#o Elegir día.
#o Pedir nombre del paciente (solo letras).
#o Si existe, cancelar y dejar el espacio vacío ("").
#5. Ver agenda del día:
#o Mostrar los turnos del día en orden (Turno 1..N), indicando “(libre)” si está vacío.
#6. Resumen general:
#o Turnos ocupados y disponibles por día.
#o Día con más turnos (o empate).
#Restricciones
#• ❌ No listas, no diccionarios, no sets, no tuplas.
#• ✅ Se permite usar "" como “vacío”.
#• ✅ Validaciones con .isalpha() y .isdigit() (sin try/except).
#2. Menú repetitivo hasta salir:
#1. Reservar turno
#2. Cancelar turno (por nombre)
#3. Ver agenda del día
#4. Ver resumen general
#5. Cerrar sistema
#3. Reservar:
#o Elegir día (1=Lunes, 2=Martes).
#o Pedir nombre del paciente (solo letras).
#o Verificar que no esté repetido en ese día (comparando con las variables ya cargadas).
#o Guardar en el primer espacio libre (ej. lunes1, lunes2…).
#4. Cancelar:
#o Elegir día.
#o Pedir nombre del paciente (solo letras).
#o Si existe, cancelar y dejar el espacio vacío ("").
#5. Ver agenda del día:
#o Mostrar los turnos del día en orden (Turno 1..N), indicando “(libre)” si está vacío.
#6. Resumen general:
#o Turnos ocupados y disponibles por día.
#o Día con más turnos (o empate).
#Restricciones
#• ❌ No listas, no diccionarios, no sets, no tuplas.
#• ✅ Se permite usar "" como “vacío”.
#• ✅ Validaciones con .isalpha() y .isdigit() (sin try/except).

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

nombre_operador = input("Ingrese el nombre de operador: ")
while nombre_operador.isalpha() == False:
    print("Use solo letras, por favor.")
    nombre_operador = input("Ingrese el nombre del operador: ")

opcion = 0
while opcion != "5":
    print()
    print("1) Reservar turno")
    print("2) Cancelar turno")
    print("3) Ver agenda del día")
    print("4) Resumen general")
    print("5) Salir")

    opcion = input("Ingrese una opción: ")
    if opcion.isdigit() == False:
        print("Error.")
    else:
        opcion = int(opcion)

        if opcion == 1:
            dia = input("Día: 1=Lunes, 2=Martes")
            if dia == "1":
                nombre_paciente = input("Nombre del paciente: ")
                while nombre_paciente.isalpha() == False:
                    print ("Use solo letras, por favor.")
                    nombre_paciente = input("Nombre del paciente: ")
                if nombre_paciente == lunes1 or nombre_paciente == lunes2 or nombre_paciente == lunes3 or nombre_paciente == lunes4:
                    print ("Ya existe.")
                else:
                    if lunes1 == "":
                        lunes1 == nombre_paciente
                        print ("Turno reservado para", nombre_paciente)
                    elif lunes2 == "":
                        lunes2 == nombre_paciente
                        print ("Turno reservado para", nombre_paciente)
                    elif lunes3 == "":
                        lunes3 == nombre_paciente
                        print ("Turno reservado para", nombre_paciente)
                    elif lunes4 == "":
                        lunes4 == nombre_paciente
                        print ("Turno reservado para", nombre_paciente)
                    else:
                        print ("No hay cupos disponibles.")
            elif dia == "2":
                nombre_paciente = input("Nombre del paciente: ")
                while nombre_paciente.isalpha() == False:
                    print ("Use solo letras, por favor.")
                    nombre_paciente = input("Nombre del paciente: ")
                if nombre_paciente == martes1 or nombre_paciente == martes2 or nombre_paciente == martes3:
                    print ("Ya existe.")
                else:
                    if martes1 == "":
                        martes1 == nombre_paciente
                        print ("Turno reservado para", nombre_paciente)
                    elif martes2 == "":
                        martes2 == nombre_paciente
                        print ("Turno reservado para", nombre_paciente)
                    elif martes3 == "":
                        martes3 == nombre_paciente
                        print ("Turno reservado para", nombre_paciente)
                    else:
                        print ("No hay cupos disponibles.")

        elif opcion == 2:
            dia = input("Día: 1=Lunes, 2=Martes")
            nombre_paciente = input("Nombre del paciente: ")
            if dia == "1":
                if lunes1 == nombre_paciente:
                    lunes1 == ""
                    print ("Turno cancelado")
                elif lunes2 == nombre_paciente:
                    lunes2 == ""
                    print ("Turno cancelado")
                elif lunes3 == nombre_paciente:
                    lunes3 == ""
                    print ("Turno cancelado")
                elif lunes4 == nombre_paciente:
                    lunes4 == ""
                    print ("Turno cancelado")
                else:
                    print ("No encontrado.")
            elif dia == "2":
                if martes1 == nombre_paciente:
                    martes1 == ""
                    print ("Turno cancelado")
                elif martes2 == nombre_paciente:
                    martes2 == ""
                    print ("Turno cancelado")
                elif martes3 == nombre_paciente:
                    martes3 == ""
                    print ("Turno cancelado")
                else:
                    print ("No encontrado.")
        
        elif opcion == 3:
            dia = input("Día: 1=Lunes, 2=Martes")
            if dia == "1":
                print()
                print ("Lunes: ")
                if lunes1 == "":
                    print ("1: Libre")
                else:
                    print ("1:", lunes1)
                if lunes2 == "":
                    print ("2: Libre")
                else:
                    print ("2:", lunes2)
                if lunes3 == "":
                    print ("3: Libre")
                else:
                    print ("3:", lunes3)
                if lunes4 == "":
                    print ("4: Libre")
                else:
                    print ("4:", lunes4)
            elif dia == "2":
                print()
                print ("martes: ")
                if martes1 == "":
                    print ("1: Libre")
                else:
                    print ("1:", martes1)
                if martes2 == "":
                    print ("2: Libre")
                else:
                    print ("2:", martes2)
                if martes3 == "":
                    print ("3: Libre")
                else:
                    print ("3:", martes3)

        elif opcion == 4:
            lunes_ocupado = 0
            if lunes1 != "":
                lunes_ocupado += 1
            if lunes2 != "":
                lunes_ocupado += 1
            if lunes3 != "":
                lunes_ocupado += 1
            if lunes4 != "":
                lunes_ocupado += 1
            martes_ocupado = 0
            if martes1 != "":
                martes_ocupado += 1
            if martes2 != "":
                martes_ocupado += 1
            if martes3 != "":
                martes_ocupado += 1
            
            print()
            print ("Lunes ocupados:", lunes_ocupado)
            print ("Libres:", 4 - lunes_ocupado)
            print ("Martes ocupados:", martes_ocupado)
            print ("Libres:", 3 - martes_ocupado)
            if lunes_ocupado > martes_ocupado:
                print ("Más turnos: Lunes")
            elif martes_ocupado < lunes_ocupado:
                print ("Más turnos: Martes")
            else:
                print ("Empate.")
                
        elif opcion == 5:
            print ("Saliendo...")
            break