#Ejercicio 4 — “Escape Room: La Bóveda”
#Historia: Sos un agente que intenta abrir una bóveda con 3 cerraduras. Tenés energía y tiempo limitados. Si abrís las 3 cerraduras antes de quedarte sin energía o sin tiempo, ganás.
#Variables iniciales (NO se piden por teclado)
#• energia = 100
#• tiempo = 12
#• cerraduras_abiertas = 0
#• alarma = False
#• codigo_parcial = ""
#Validaciones obligatorias
#• No usar try/except.
#• Pedir nombre del agente y validar con .isalpha() en un while.
#• Validar opciones del menú y cualquier número pedido con .isdigit() en un while.
#• El juego debe funcionar con estructuras secuenciales, condicionales y repetitivas (puede usar funciones propias del lenguaje como .lower(), len(), formateo, etc.).
#Regla anti-spam (muy importante): Para evitar que el jugador gane eligiendo “Forzar cerradura” 3 veces seguidas al iniciar:
#✅ Si el jugador elige Forzar cerradura (opción 1) 3 veces seguidas, entonces:
#• se cobra el costo normal (-20 energía, -2 tiempo),
#• NO abre cerradura, y
#• se activa la alarma automáticamente (alarma = True) porque “la cerradura se trabó”.
#Si el jugador elige opción 2 o 3, se corta la racha de “forzar seguidas”.
#Menú de acciones (se repite mientras el juego siga)
#El juego continúa mientras:
#• energia > 0, tiempo > 0, cerraduras_abiertas < 3
#• y no esté bloqueado por alarma.
#En cada turno mostrar el estado y el siguiente menú:
#1. Forzar cerradura (costo: -20 energía, -2 tiempo)
#o Si la energía está por debajo de 40, hay “riesgo de alarma”:
#▪ pedir un número 1-3 (validado). Si elige 3 → alarma=True.
#o Si no hay alarma, abre 1 cerradura.
#o Regla anti-spam: si es la 3ra vez seguida forzando, se activa alarma y no abre.
#2. Hackear panel (costo: -10 energía, -3 tiempo)
#o Debe usar un for de 4 pasos mostrando progreso.
#o En cada paso sumar una letra al codigo_parcial (por ejemplo “A”).
#o Si len(codigo_parcial) >= 8, se abre automáticamente 1 cerradura si todavía faltan.
#3. Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)
#Regla de bloqueo por alarma
#• Si alarma == True y tiempo <= 3 y todavía no se abrió la bóveda, el sistema se bloquea y se pierde.
#Condiciones de fin
#• Si cerraduras_abiertas == 3 → VICTORIA
#• Si energia <= 0 o tiempo <= 0 → DERROTA
#• Si se bloquea por alarma → DERROTA (bloqueo)

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0

jugador = input("Ingresa tu nombre: ")
while jugador.isalpha() == False:
    print ("Usá solo letras.")
    jugador = input("Ingresa tu nombre: ")

print ("Bienvenido", jugador)
print ("En este Esape Room tenes que abrir 3 cerraduras. Que la suerte te acompañe.")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and alarma == False:
    print ("Energia:", energia, "| Tiempo:", tiempo, "|Cerraduras:", cerraduras_abiertas)

    print ("1) Forzar cerradura")
    print ("2) Hackear panel")
    print ("3) Descansar")

    opcion = input("Elegí una opción: ")
    while opcion.isdigit() == False:
        print ("Error. Usa solo números.")
        opcion = input("Elegí una opción: ")
    
    opcion = int(opcion)
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1
        print ("Estás intentando forzar la cerradura...")
        if energia < 40:
            print ("¡Cuidado! Riesgo de activar la alarma")
        if racha_forzar == 3:
            print ("¡La cerradura se trabó y se activó la alarma!")
            alarma = True
        else: 
            cerraduras_abiertas += 1
            print ("¡Bien! Abriste una cerradura")

    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0
        print ("Intentas hackear el panel...")
        pasos = 0
        while pasos < 4:
            codigo_parcial = codigo_parcial + "A"
            pasos += 1
            print ("Progreso:", codigo_parcial)
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print ("¡Hackeaste tan bien que abriste una cerradura!")
            codigo_parcial = ""

    elif opcion == 3:
        tiempo -= 1
        racha_forzar = 0
        print ("Te tomas un descanso... zzz...")
        if energia < 100:
            energia += 15
        if energia > 100:
            energia = 100
        if alarma == True:
            energia -= 10
            print ("La alarma hace que te empieces a agotar.")


    else:
        print ("Opción inválida")

    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        print ("El sistema se ha bloqueado.")
        break

print()
if cerraduras_abiertas == 3:
    print ("¡Bien hecho! Lograste abrir la bóveda exitosamente")
elif energia <= 0 or tiempo <= 0:
    print ("Perdiste. Te tardaste demasiado")
elif alarma == True:
    print ("Perdiste. Activaste la alarma y te atraparon")