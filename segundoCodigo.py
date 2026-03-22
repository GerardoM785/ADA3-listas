# ------------------------------
# Nodo para ingredientes
# ------------------------------
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.sig = None


# ------------------------------
# Lista enlazada de ingredientes
# ------------------------------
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
        lista = []
        while actual:
            lista.append(actual.dato)
            actual = actual.sig
        return lista

    # 🔥 Eliminar ingredientes repetidos
    def eliminar_repetidos(self):
        vistos = set()
        actual = self.cabeza
        anterior = None

        while actual:
            if actual.dato in vistos:
                # eliminar nodo repetido
                anterior.sig = actual.sig
            else:
                vistos.add(actual.dato)
                anterior = actual
            actual = actual.sig


# ------------------------------
# Clase Postre
# ------------------------------
class Postre:
    def __init__(self, nombre):
        self.nombre = nombre
        self.ingredientes = ListaIngredientes()


# ------------------------------
# Lista principal de postres
# ------------------------------
postres = []


# ------------------------------
# Buscar postre
# ------------------------------
def buscar_postre(nombre):
    for p in postres:
        if p.nombre == nombre:
            return p
    return None


# ------------------------------
# a) Imprimir ingredientes
# ------------------------------
def imprimir_ingredientes(nombre):
    postre = buscar_postre(nombre)
    if postre:
        print(f"Ingredientes de {nombre}: {postre.ingredientes.mostrar()}")
    else:
        print("❌ Postre no encontrado")


# ------------------------------
# b) Insertar ingrediente
# ------------------------------
def insertar_ingrediente(nombre, ingrediente):
    postre = buscar_postre(nombre)
    if postre:
        postre.ingredientes.insertar(ingrediente)
        print("✅ Ingrediente agregado")
    else:
        print("❌ Postre no encontrado")


# ------------------------------
# c) Eliminar ingrediente
# ------------------------------
def eliminar_ingrediente(nombre, ingrediente):
    postre = buscar_postre(nombre)
    if postre:
        if postre.ingredientes.eliminar(ingrediente):
            print("✅ Ingrediente eliminado")
        else:
            print("❌ Ingrediente no encontrado")
    else:
        print("❌ Postre no encontrado")


# ------------------------------
# d) Agregar postre
# ------------------------------
def agregar_postre(nombre, lista_ingredientes):
    nuevo = Postre(nombre)

    for ing in lista_ingredientes:
        nuevo.ingredientes.insertar(ing)

    postres.append(nuevo)
    postres.sort(key=lambda x: x.nombre)
    print("✅ Postre agregado")


# ------------------------------
# e) Eliminar postre
# ------------------------------
def eliminar_postre(nombre):
    global postres
    for i, p in enumerate(postres):
        if p.nombre == nombre:
            postres.pop(i)
            print("✅ Postre eliminado")
            return
    print("❌ Postre no encontrado")


# ------------------------------
# 🔥 2) Eliminar repetidos
# ------------------------------
def eliminar_repetidos_postres():
    global postres

    try:
        nombres_vistos = set()
        nuevos_postres = []

        for p in postres:
            if p.nombre not in nombres_vistos:
                nombres_vistos.add(p.nombre)

                # eliminar repetidos en ingredientes
                p.ingredientes.eliminar_repetidos()

                nuevos_postres.append(p)

        postres = nuevos_postres
        print("✅ Repetidos eliminados correctamente")

    except Exception as e:
        print("❌ Error al eliminar repetidos:", e)


# ------------------------------
# PRUEBAS
# ------------------------------
agregar_postre("Flan", ["leche", "huevo", "azucar", "leche"])
agregar_postre("Gelatina", ["agua", "azucar", "agua"])
agregar_postre("Flan", ["vainilla"])  # repetido

print("\nAntes de eliminar repetidos:")
for p in postres:
    print(p.nombre, p.ingredientes.mostrar())

eliminar_repetidos_postres()

print("\nDespués de eliminar repetidos:")
for p in postres:
    print(p.nombre, p.ingredientes.mostrar())