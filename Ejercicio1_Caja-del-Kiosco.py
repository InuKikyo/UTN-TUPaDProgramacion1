#Ejercicio 1— “Caja del Kiosco”
#Objetivo: Simular una compra con validaciones y cálculo de total.
#Requisitos
#1. Pedir nombre del cliente (solo letras, validar con .isalpha() en while).
#2. Pedir cantidad de productos a comprar (número entero positivo, validar con .isdigit() en while).
#3. Por cada producto (usar for):
#o Pedir precio (entero, validar .isdigit()).
#o Pedir si tiene descuento S/N (validar con while, aceptar s o n en cualquier mayuscula/minuscula).
#o Si tiene descuento: aplicar 10% al precio de ese producto.
#4. Al final mostrar:
#o Total sin descuentos
#o Total con descuentos
#o Ahorro total
#o Promedio por producto (usar float y formatear con :.2f, ejem:
#x = 3.14159
#print(f"{x:.2f}"))
#Validaciones obligatorias
#• Sin try/except.
#• No aceptar vacío en nombre (si queda vacío, es error).
#• Cantidad > 0 (si ingresa 0, volver a pedir).
#Salida esperada (ejemplo)
#Cliente: Ana
#Cantidad de productos: 3
#Producto 1 - Precio: 100 Descuento (S/N): s
#Producto 2 - Precio: 50 Descuento (S/N): n
#Producto 3 - Precio: 200 Descuento (S/N): s
#Total sin descuentos: $350
#Total con descuentos: $320.00
#Ahorro: $30.00
#Promedio por producto: $106.67

nombre = input("Ingrese su nombre: ")
while nombre.isalpha() == False:
    print ("Use solo letras, por favor.")
    nombre = input("Ingrese su nombre: ")

cantidad = input("Ingrese la cantidad de productos: ")
while cantidad.isdigit() == False or int(cantidad) <= 0:
    print ("Ingrese un número mayor que 0, por favor.")
    cantidad = input("Ingrese la cantidad de produtos: ")
cantidad = int(cantidad)

total = 0
total_desc = 0 

for i in range (cantidad):
    print(f"Producto", i+1)

    precio = input("Precio: ")
    while precio.isdigit() == False:
        print ("Error.")
        precio = input("Precio: ")
    precio = int(precio)
    descuento = input("¿Tiene descuento? (s/n): ")
    while descuento != "s" and descuento != "n":
        print ("Error.")
        descuento = input("¿Tiene descuento? (s/n): ")
        
    total = total + precio
    if descuento == "s":
        total_desc = total_desc + (precio * 0.9)
    else:
        total_desc = total_desc + precio

    ahorro = total - total_desc
    promedio = total_desc / cantidad

print (f"Cliente: {nombre}")
print (f"Cantidad de productos: {cantidad}")
print (f"Total sin descuento: {total}")
print (f"Total con descuento: {total_desc: .2f}")
print (f"Ahorro: {ahorro: .2f}")
print (f"Promedio: {promedio: .2f}")