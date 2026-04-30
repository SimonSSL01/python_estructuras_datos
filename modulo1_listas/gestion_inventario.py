# Lista principal del inventario: cada producto tiene [nombre, stock, precio]
inventario = [
    ["Manzanas", 50, 0.5],
    ["Uvas", 20, 1.2],
    ["Quesito", 15, 0.8]
]

# Cambia el precio de un producto existente
def actualizar_precio(producto, nuevo_precio):
    for p in inventario:
        if p[0] == producto:
            p[2] = nuevo_precio   # el precio está en la posición 2
            break

# Descuenta stock si hay suficiente cantidad
def registrar_venta(producto, cantidad):
    for p in inventario:
        if p[0] == producto:
            if p[1] >= cantidad:
                p[1] -= cantidad   # resta del stock (posición 1)
            break

# Agrega un producto nuevo o suma stock si ya existe
def anadir_producto(producto, cantidad, precio):
    encontrado = False
    for p in inventario:
        if p[0] == producto:
            p[1] += cantidad
            encontrado = True
            break
    if not encontrado:
        # Si no existía, lo añade al final
        inventario.append([producto, cantidad, precio])

# Muestra todo el inventario en pantalla
def mostrar_inventario():
    for p in inventario:
        print(f"Producto: {p[0]} | Stock: {p[1]} | Precio: {p[2]}")

# Pruebas del sistema
actualizar_precio("Quesito", 1.5)
registrar_venta("Manzanas", 10)
anadir_producto("Huevos", 30, 0.1)

mostrar_inventario()