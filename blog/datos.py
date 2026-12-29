import json
from blog.modelos import Autor, Post

def cargar_posts():
    posts = []
    try:
        with open("posts.json", "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        if not isinstance(datos, list):
            print("El archivo debe contener una lista")
            return posts

        for dato in datos:
            try:
                autor = Autor(
                    dato["autor"]["nombre"],
                    dato["autor"]["bio"],
                    dato["autor"]["especialidad"],
                    dato["autor"]["redes_sociales"]
                )
                post = Post(
                    dato["id"],
                    dato["titulo"],
                    dato["contenido"],
                    autor,
                    dato["tags"],
                    dato["estado"]
                )

                posts.append(post)

            except (KeyError, TypeError):
                print("Post con datos incorrectos o incompletos")
    except FileNotFoundError:
        print("El archivo no existe")
    except json.JSONDecodeError:
        print("El archivo está vacío o contiene JSON inválido")

    return posts

def guardar_posts(posts):
    datos = []
    try:
        for post in posts:
            datos.append(post.to_dict())
        with open("posts.json", "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
        return True
    except (TypeError, AttributeError, ValueError, OSError):
        print("No se pudieron guardar los posts")
        return False
