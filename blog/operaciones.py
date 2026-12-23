def listar_posts(lista):
    print("Posts disponibles:")
    for post in lista:
        try:
            print(f"ID: {post['id']}| Título: {post['titulo']}| Nombre del autor: {post['autor']['nombre']} | Estado: {post['estado']}")
        except (KeyError, TypeError):
            print("El post tiene datos incorrectos o incompletos")

def buscar_por_titulo(lista, termino):
    if not termino.strip():
        print("Búsqueda vacía")
        return
    encontrado = False
    for post in lista:
        try:
            if termino in post["titulo"].lower():
                print(f"ID: {post['id']}| Título: {post['titulo']}| Nombre del autor: {post['autor']['nombre']} | Estado: {post['estado']}")
                encontrado = True
        except (KeyError, TypeError,AttributeError):
            continue
    if encontrado== False:
        print("No se encontraron publicaciones")

def filtrar_por_tag(lista, tag):
    if not tag.strip():
        print("Tag vacío")
        return
    encontrado = False
    for post in lista:
        try:
            if not isinstance(post["tags"], list):
                continue
            for busqueda in post["tags"]:
                if tag == busqueda.lower():
                    print(f"ID: {post['id']}| Título: {post['titulo']}| Nombre del autor: {post['autor']['nombre']} | Estado: {post['estado']}")
                    encontrado = True
                    break
        except (KeyError, TypeError, AttributeError):
            continue
    if encontrado == False:
        print("No se encontraron publicaciones")
