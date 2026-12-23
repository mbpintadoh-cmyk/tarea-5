from blog.datos import claves, estados_post
def validar_post(post):
    if not isinstance(post, dict):
        print("El post no es un diccionario")
        return False
    for clave in claves:
        if clave not in post:
            print(f"falta la clave '{clave}' en el post")
            return False
    if not isinstance(post["autor"], dict):
        print("El autor no es un diccionario")
        return False 
    if not isinstance(post["tags"], list):
        print("Los tags no son una lista")
        return False
    #extra:
    if not isinstance(post["titulo"],str):
        print("El título debe ser un texto")
        return False
    if not post["titulo"].strip():
        print("El título está vacío")
        return False
    if not isinstance(post["contenido"], str):
        print("El contenido debe ser un texto")
        return False
    if not post["contenido"].strip():
        print("El contenido está vacío")
        return False
    if "nombre" not in post["autor"]:
        print("Falta la clave 'nombre' en el autor")
        return False
    #encontrando el error que modifiqué
    if post["estado"] not in estados_post:
        print(f"El estado '{post['estado']}' no es válido.")
        return False
    return True
