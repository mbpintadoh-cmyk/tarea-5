from blog.datos import posts, claves, estados_post, etiquetas_blog
from blog.validaciones import validar_post
from blog.menu import mostrar_menu
from blog.operaciones import listar_posts, buscar_por_titulo, filtrar_por_tag

if __name__ == "__main__":
    while True:
        opcion = mostrar_menu()
        if opcion == 1:
            listar_posts(posts)
        elif opcion == 2:
            termino= input("Buscar por título: ").lower()
            buscar_por_titulo(posts,termino)
        elif opcion == 3:
            tag = input("Buscar por tag: ").lower()
            filtrar_por_tag(posts,tag)
        elif opcion == 4:
            for post in posts:
                if not isinstance(post, dict):
                    print("Post inválido: no es un diccionario.")
                    continue
                if validar_post(post):
                    print(f"Post {post.get('id')}: válido.")
                else:
                    print(f"Post {post.get('id')}: inválido.")

        elif opcion == 5:
            print("Saliendo del programa. ¡Nos vemos pronto!")
            break
        elif opcion is not None:
            print("Opción inválida. Por favor, ingrese un número del 1 al 5.")
        else:
            continue