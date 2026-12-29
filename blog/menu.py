def mostrar_menu():
    print( "-------- MENU DEL BLOG ----------\n1. Ver todos los posts\n2. Buscar por título \n3. Filtrar por tag\n4. Crear nuevo  post\n5. Validar posts. \n6. Guardar post en Json\n7. Salir." )
    try:
        opcion = int(input("Ingrese una opción: "))
        return opcion
    except ValueError:
        print("Por favor, ingrese un numero entero.")
    return None
