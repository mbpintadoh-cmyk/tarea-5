from blog.modelos import Autor, Post

def mostrar_posts(lista):

    if not lista:
        print("No se encontraron publicaciones")
        return

    for post in lista:
        try:
            print(f"ID: {post.id} | Título: {post.titulo} | Autor: {post.autor.nombre} | Estado: {post.estado}")

        except (TypeError, AttributeError):
            print("El post tiene datos incorrectos")

def crear_post(blog):
    nuevo_id = 1

    for post in blog.obtener_posts():
        if isinstance(post.id, int):
            if post.id >= nuevo_id:
                nuevo_id = post.id + 1

    titulo = input("Título: ")
    contenido = input("Contenido: ")
    nombre = input("Nombre del autor: ")
    bio = input("Biografía: ")
    especialidad = input("Especialidad: ")
    redes_sociales = input("Redes sociales (separado por comas): ").split(",")
    tags = input("Etiquetas: (separadas por comas) ").split(",")
    estado = input("Estado (borrador, publicado, archivado): ").lower().strip()

    autor = Autor(nombre, bio, especialidad, redes_sociales)

    post = Post(nuevo_id, titulo, contenido, autor, tags, estado)

    return post
