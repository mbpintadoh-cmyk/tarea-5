class Autor: 
    def __init__(self, nombre, bio, especialidad, redes_sociales):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad
        self.redes_sociales = redes_sociales

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": self.redes_sociales
        }

class Post:
    def __init__(self, id, titulo, contenido, autor, tags, estado):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.tags = tags
        self.estado = estado

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": self.autor.to_dict(),
            "tags": self.tags,
            "estado": self.estado
        }

class Blog:
    def __init__ (self, posts):
        self.posts = posts

    def listar_posts(self):
        print("Posts disponibles:")
        return self.posts

    def buscar_posts_por_titulo(self, termino):
        resultados = []
        for post in self.posts:
            try:
                if termino.lower() in post.titulo.lower():
                    resultados.append(post)
            except (AttributeError, TypeError):
                continue

        return resultados
    
    def filtrar_posts_por_tag(self, tag):
        resultados = []
        for post in self.posts:
            try:
                if not isinstance(post.tags, list):
                        continue
                for busqueda in post.tags:
                    if tag.lower() == busqueda.strip().lower():
                        resultados.append(post)
                        break
            except (AttributeError, TypeError):
                continue
        return resultados

    def agregar_posts(self, post):
        self.posts.append(post)

    def validar_post(self, post):
        from blog.validaciones import validar_post
        return validar_post(post)

    def validar_posts(self):
        resultados = []
        for post in self.posts:
            mensaje = self.validar_post(post)
            if isinstance(post, Post):
                resultados.append(f"Post {post.id}: {mensaje}")
            else:
                resultados.append(mensaje)
        return resultados
    
    def obtener_posts(self):
        return self.posts
