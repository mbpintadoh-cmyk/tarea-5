DESCRIPCION
Sistema de blog desarrollado en Python utilizando programación
orientada a objetos y persistencia de datos mediante JSON.

¿QUÉ HACE?
- Listar publicaciones.
- Buscar publicaciones por título.
- Filtrar publicaciones por etiquetas.
- Crear publicaciones.
- Validar publicaciones.
- Guardar y cargar publicaciones desde JSON.

CLASES
- Autor: almacena los datos del autor.
- Post: representa una publicación y su autor.
- Blog: administra las publicaciones y sus operaciones.

ALMACENAMIENTO
Los datos se guardan en posts.json.
Al iniciar el programa, los datos se convierten en objetos.
Al guardar, los objetos se convierten en diccionarios mediante to_dict().

EJECUCION
Primero ingresar a la carpeta principal usando el comando "cd .." en la terminal. Luego ingresar a la carpeta blog_consola2" usando el coamndo "cd blog_consola2". Finalmente ingresar al menú desplegable con el comando "python main.py" e ingresar la opción deseada
