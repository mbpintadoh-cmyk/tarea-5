def mostrar_menu():
    print( "-------- MENU DEL BLOG ----------\n1. Ver todos los posts\n2. Buscar por título \n3. Filtrar por tag\n4. Validar posts. \n5. Salir." )
    try:
        opcion = int(input("Ingrese una opción: "))
        return opcion
    except ValueError:
        print("Por favor, ingrese un numero entero.")
    return None
