from blog.modelos import Autor, Post

def validar_post(post):
    if not isinstance(post, Post):
        return "No es un objeto Post"

    if not isinstance(post.autor, Autor):
        return "Autor inválido"

    if not isinstance(post.tags, list):
        return "Los tags no son una lista"

    try:
        if not post.titulo.strip():
            return "Título vacío"

        if not post.contenido.strip():
            return "Contenido vacío"

        if not post.autor.nombre.strip():
            return "Nombre del autor vacío"

        if not post.tags:
            return "Faltan etiquetas"

        for tag in post.tags:
            if not tag.strip():
                return "Etiqueta vacía"

    except (TypeError, AttributeError):
        return "Datos incorrectos"

    if post.estado not in ("borrador", "publicado", "archivado"):
        return "Estado no válido"

    return "válido"
