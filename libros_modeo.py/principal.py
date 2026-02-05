from libro_modelo import Libro_modelo
from Autores import autor
from Libro_bd import base_datos_libro
from api_datos_autores import Api_lista_autores

obj_api_autores= Api_lista_autores()
obj_bd= base_datos_libro()

obj_autor=autor("violencia", "Juan Diego", "34", "1990", "aleman")
obj_autor1=autor("romance", "Laurens", "31", "1993", "colombia")
obj_autor2=autor("terro", "Juan Camilo", "24", "1989", "argentina")

lista_datos_autor=["Emy","Lozano", "23/06/2005", "Colombiana"]
lista_datos_autor1=["Pedrito","Perez", "24/06/1992", "Argentino"]
lista_datos_autor2=["Salome","Gomez", "29/12/2000", "Estadonudense"]
obj_libro1 =Libro_modelo("6 de enero","343 hojas","Moana","Accion")
obj_libro2 =Libro_modelo("7 de enero","356 hojas","Yo antes de ti","Romance y comedia")
obj_libro3 =Libro_modelo("30 de octubre","309 hojas","El principito","Aventura")

obj_api_autores.guardar_autores(obj_autor)
obj_api_autores.guardar_autores(obj_autor1)
obj_api_autores.guardar_autores(obj_autor2)

obj_bd.guardar_libros(obj_libro1)
obj_bd.guardar_libros(obj_libro2)
obj_bd.guardar_libros(obj_libro3)

obj_bd.mostrar_info()
obj_bd.ver_array()
obj_api_autores.mostrar_info()









