perfil_autor = {
    "nombre": "Maria",
    "bio": "Desarrolladora web y creadora de contenido sobre programación",
    "especialidad": "Python y Django",
    "redes_sociales": ["@maria_python","@maria_django" ]
}

#Tupla de estados
estados_post= ("borrador", "publicado", "archivado")

#Set de etiquetas del blog
etiquetas_blog= {"Python", "Django", "Web", "Backend", "Python" }

#Tupla con todas las claves que debe tener un post
claves=("id", "titulo", "contenido", "autor", "tags", "estado")

#Lista de publicaciones del blog
posts = [
    {
        "id": 1,
        "titulo": "Primeros pasos con Python",
        "contenido": "En este post veremos como empezar a programar con Python",
        "autor": perfil_autor,
        "tags": ["Python", "Principiantes"],
        "estado": "pendiente"  #aqui se encuentra el error
    },
    {
        "id": 2,
        "titulo": "Qué es Django",
        "contenido": "Django es un framework web creado en Python",
        "autor": perfil_autor,
        "tags": ["Python", "Django", "Web"],
        "estado": "borrador"
    },
    {
        "id": 3,
        "titulo": "Organizando datos con listas",
        "contenido": "Las listas permiten guardar varios elementos en una sola variable",
        "autor": perfil_autor,
        "tags": ["Python", "listas"],
        "estado": "archivado"
    }
]
