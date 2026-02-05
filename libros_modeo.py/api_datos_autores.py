class Api_lista_autores:
    def __init__(self):
        self.Api_lista_autores= []
    
    def guardar_autores(self, lista_autor):
        dato=[lista_autor.get_nombre(), lista_autor.get_fecha()]
        self.Api_lista_autores.append(dato)
        
    def extender_autores(self, Nueva_lista ):
        self.Api_lista_autores.extend(Nueva_lista)
    
    def Insertar_autores(self, lista_autor, pos_index):
        self.Api_lista_autores.insert(pos_index, lista_autor)

    def Remover_autores(self, lista_autor):
        self.Api_lista_autores.remove(lista_autor)

    def Eliminar_autores(self, pos_index):
        self.Api_lista_autores.pop(pos_index)

    def buscar_autores(self, Nombre_lista):
        self.Api_lista_autores.index(Nombre_lista)

    def contar_autores(self, valor):
        self.Api_lista_autores.count(valor)

    def ordenar_autores(self):
        self.Api_lista_autores.sort()
    
    def invertir_autores(self):
        self.Api_lista_autores.reverse()  

    def mostrar_info(self):
        for i in range(len(self.Api_lista_autores)):
            print(self.Api_lista_autores[i])
            for j in range(len(self.Api_lista_autores[i])):
                info=self.Api_lista_autores[i][j]
                print(info)