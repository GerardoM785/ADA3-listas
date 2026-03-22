# Nodo para ingredientes
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.sig = None


# Lista enlazada de ingredientes
class ListaIngredientes:
    def __init__(self):
        self.cabeza = None

    def insertar(self, dato):
        nuevo = Nodo(dato)
        if not self.cabeza:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.sig:
                actual = actual.sig
            actual.sig = nuevo

    def eliminar(self, dato):
        actual = self.cabeza
        anterior = None

        while actual:
            if actual.dato == dato:
                if anterior:
                    anterior.sig = actual.sig
                else:
                    self.cabeza = actual.sig
                return True
            anterior = actual
            actual = actual.sig
        return False

    def mostrar(self):
        actual = self.cabeza
        ingredientes = []
        while actual:
            ingredientes.append(actual.dato)
            actual = actual.sig
        return ingredientes


# Clase Postre
class Postre:
    def __init__(self, nombre):
        self.nombre = nombre
        self.ingredientes = ListaIngredientes()


# Lista principal de postres
postres = []


# 🔍 Buscar postre
def buscar_postre(nombre):
    for p in postres:
        if p.nombre == nombre:
            return p
    return None


# a) Imprimir ingredientes
def imprimir_ingredientes(nombre):
    postre = buscar_postre(nombre)
    if postre:
        print("Ingredientes:", postre.ingredientes.mostrar())
    else:
        print("Postre no encontrado")


# b) Insertar ingrediente
def insertar_ingrediente(nombre, ingrediente):
    postre = buscar_postre(nombre)
    if postre:
        postre.ingredientes.insertar(ingrediente)
        print("Ingrediente agregado")
    else:
        print("Postre no encontrado")


# c) Eliminar ingrediente
def eliminar_ingrediente(nombre, ingrediente):
    postre = buscar_postre(nombre)
    if postre:
        if postre.ingredientes.eliminar(ingrediente):
            print("Ingrediente eliminado")
        else:
            print("Ingrediente no encontrado")
    else:
        print("Postre no encontrado")


# d) Agregar postre
def agregar_postre(nombre, lista_ingredientes):
    if buscar_postre(nombre):
        print("El postre ya existe")
        return

    nuevo = Postre(nombre)
    for ing in lista_ingredientes:
        nuevo.ingredientes.insertar(ing)

    postres.append(nuevo)
    postres.sort(key=lambda x: x.nombre)  # ordenar alfabéticamente
    print("Postre agregado")


# e) Eliminar postre
def eliminar_postre(nombre):
    global postres
    for i, p in enumerate(postres):
        if p.nombre == nombre:
            postres.pop(i)
            print("Postre eliminado")
            return
    print("Postre no encontrado")


# ------------------------------
# PRUEBA DEL PROGRAMA
# ------------------------------

agregar_postre("Flan", ["leche", "huevo", "azucar"])
agregar_postre("Gelatina", ["agua", "gelatina", "azucar"])

imprimir_ingredientes("Flan")

insertar_ingrediente("Flan", "vainilla")
imprimir_ingredientes("Flan")

eliminar_ingrediente("Flan", "huevo")
imprimir_ingredientes("Flan")

eliminar_postre("Gelatina")