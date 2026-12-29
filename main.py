from blog.modelos import Blog
from blog.datos import cargar_posts, guardar_posts
from blog.menu import mostrar_menu
from blog.operaciones import mostrar_posts, crear_post

if __name__ == "__main__":

    posts = cargar_posts()
    blog = Blog(posts)

    while True:
        opcion = mostrar_menu()

        if opcion == 1:
            mostrar_posts(blog.listar_posts())

        elif opcion == 2:
            termino = input("Buscar por título: ").strip()

            if not termino:
                print("Búsqueda vacía")
            else:
                mostrar_posts(blog.buscar_posts_por_titulo(termino))

        elif opcion == 3:
            tag = input("Buscar por tag: ").strip()

            if not tag:
                print("Tag vacío")
            else:
                mostrar_posts(blog.filtrar_posts_por_tag(tag))

        elif opcion == 4:
            post = crear_post(blog)
            mensaje = blog.validar_post(post)

            if mensaje == "válido":
                blog.agregar_posts(post)
                print("Post agregado correctamente")
            else:
                print(mensaje)

        elif opcion == 5:
            for resultado in blog.validar_posts():
                print(resultado)

        elif opcion == 6:
            if guardar_posts(blog.obtener_posts()):
                print("Publicaciones guardadas correctamente")

        elif opcion == 7:
            print("Gracias por usar el blog. ¡Nos vemos pronto!")
            break

        elif opcion is not None:
            print("Opción inválida. Ingrese un número del 1 al 7")
