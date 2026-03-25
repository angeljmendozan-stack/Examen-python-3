# Diccionario
productos = {1: 'Pantalones', 2: 'Camisas', 3: 'Corbatas', 4: 'Casacas'}
precios = {1: 200.0, 2: 120.0, 3: 50.0, 4: 350.0}
stock = {1: 50, 2: 45, 3: 30, 4: 15}

# Mostrar productos
def mostrar():
    print("\nLista de Productos:")
    print("-----------------------------")
    for i in productos:
        print(i, productos[i], precios[i], stock[i])
    print("-----------------------------")

# Agregar producto
def agregar():
    nuevo_id = len(productos) + 1
    nombre = input("Nombre: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Stock: "))

    productos[nuevo_id] = nombre
    precios[nuevo_id] = precio
    stock[nuevo_id] = cantidad

    print("Producto agregado")

# Eliminar producto
def eliminar():
    id_eliminar = int(input("ID a eliminar: "))

    if id_eliminar in productos:
        del productos[id_eliminar]
        del precios[id_eliminar]
        del stock[id_eliminar]
        print("Producto eliminado")
    else:
        print("ID no existe")

# Actualizar producto
def actualizar():
    id_act = int(input("ID a actualizar: "))

    if id_act in productos:
        nombre = input("Nuevo nombre: ")
        precio = float(input("Nuevo precio: "))
        cantidad = int(input("Nuevo stock: "))

        productos[id_act] = nombre
        precios[id_act] = precio
        stock[id_act] = cantidad

        print("Producto actualizado")
    else:
        print("ID no existe")

# Menú principal
while True:
    mostrar()
    print("1. Agregar")
    print("2. Eliminar")
    print("3. Actualizar")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        agregar()
    elif opcion == "2":
        eliminar()
    elif opcion == "3":
        actualizar()
    elif opcion == "4":
        print("Fin del programa")
        break
    else:
        print("Opción incorrecta")