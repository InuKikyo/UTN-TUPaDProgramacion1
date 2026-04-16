#Ejercicio 2 — “Acceso al Campus y Menú Seguro”
#Objetivo: Login con intentos + menú de acciones con validación estricta.
#Requisitos
#1. Definir credenciales fijas en el código:
#o usuario correcto: "alumno"
#o clave correcta: "python123"
#2. Permitir máximo 3 intentos para ingresar usuario y clave.
#3. Si falla 3 veces: mostrar “Cuenta bloqueada” y terminar.
#4. Si ingresa bien: mostrar un menú repetitivo (usar while) hasta elegir salir:
#1. Ver estado de inscripción (mostrar “Inscripto”)
#2. Cambiar clave (pedir nueva clave y confirmación; deben coincidir)
#3. Mostrar mensaje motivacional (1 frase)
#4. Salir
#5. Validación del menú:
#o Debe ser número (.isdigit())
#o Debe estar entre 1 y 4
#Cambio de clave
#• La nueva clave debe tener mínimo 6 caracteres (validar con len()), si no, rechazar.
#Salida esperada
#Intento 1/3 - Usuario: alumno
#Clave: xxx
#Error: credenciales inválidas.
#Intento 2/3 - Usuario: alumno
#Clave: python123
#Acceso concedido.
#1) Estado 2) Cambiar clave 3) Mensaje 4) Salir
#Opción: a
#Error: ingrese un número válido.
#Opción: 5
#Error: opción fuera de rango.
#Opción: 2
#Nueva clave: 123
#Error: mínimo 6 caracteres.

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

while intentos < 3:
    print ("Intento", intentos + 1, "/3")

    usuario = input("Ingrese su nombre de ususario: ")
    clave = input("Ingrese su clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print ("Acceso concedido.")
        acceso = True
        break
    else:
        print ("Error. El usuario y/o clave son incorrectos.")
        intentos = intentos + 1

if acceso == False:
    print ("Se ha bloqueado su cuenta")
else:
    opcion = 0
    while opcion != "4":
        print ()
        print ("1) Estado")
        print ("2) Cambiar clave")
        print ("3) Mensaje motivacional")
        print ("4) Salir")

        opcion = input("Seleccione una opción: ")

        if opcion.isdigit() == False:
            print ("Error. Ingrese un número válido")
        else:
            opcion = int(opcion)

            if opcion < 1 or opcion > 4:
                print ("La opción no está en el rango.")
            else:
                if opcion == 1:
                    print ("Estado: Inscripto")
                elif opcion == 2:
                    nueva_clave = input("Ingrese una nueva clave: ")

                    while len(nueva_clave) <6:
                        print ("Error. La clave debe tener un mínimo de 6 caracteres.")
                        nueva_clave = input("Ingrese una nueva clave: ")
                    confirmar = input(" Confirme su clave: ")

                    while confirmar != nueva_clave:
                        print ("Las claves no coinciden.")
                        confirmar = input("Confirme su clave: ")
                    clave_correcta = nueva_clave
                    print ("Clave cambiada exitosamente")

                elif opcion == 3:
                    print ("Vas muy bien. Mantené tu determinación y seguí así")
                elif opcion == 4:
                    print ("Saliendo...")
                    break