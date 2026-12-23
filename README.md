DESCRIPCIÓN
Es un sistema de blog por consola desarrollado con el lenguaje python en Visual Studio Code. Se utilizó las funciones del módulo 4 y se organizaron en distintos módulos y paquetes para facilitar el manejo del sistema

¿COMO FUNCIONA?
El sistema funciona mediante la selección entre 5 opciones en un menú:
1. Mostrar todas las publicaciones
2. Buscar publicaciones por título
3. Filtrar publicaciones por tag
4. Validar la información de las publicaciones
5. Salir del programa

ORGANIZACION DEL PROYECTO
- main.py: contiene el menú pricipal y conecta los diferentes módulos mediante imports
- datos.py: contiene los diccionarios, tuplas y listas con los datos del blog
- menu.py: contiene la funcion que se encarga de mostrar el menú y de solicitar una opción al usuario
- operaciones.py:contiene las funciones para listas, buscar y filtrar publicaciones
- validaciones.py: contiene la función que verifica si los posts son válidos
- __init__.py: carpeta vacía que permite identificar la carpeta blog como un paquete

INSTRUCCIONES DE EJECUCIÓN
Primero se debe abrir la carpeta blog_consola en Visual Studio Code, para ello, abrir la terminal y escribir el comando: "cd blog_consola". Luego, ejecutar el comando: "python main.py". Finalmente, seleccionar una de las opciones que aprecen en el menú.
