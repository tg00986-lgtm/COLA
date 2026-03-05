from queue import Queue
import random

class Cola:
    # Constructor
    def __init__(self):
        self.cola = Queue()

    def esta_vacia(self):
        return self.cola.empty()

    def agregar(self, elemento):
        self.cola.put(elemento)

    def eliminar(self):
        if not self.esta_vacia():
            return self.cola.get()
        return "La cola está vacía"

    def mostrar_frente(self):
        if not self.esta_vacia():
            return self.cola.queue[0]
        return "La cola está vacía"

    def mostrar_final(self):
        if not self.esta_vacia():
            return self.cola.queue[-1]
        return "La cola está vacía"

    def mostrar_cola(self):
        return list(self.cola.queue)

    def destruir(self):
        while not self.esta_vacia():
            self.cola.get()

    def eliminar_elemento(self, elemento):
        nueva = Queue()
        eliminado = False

        while not self.esta_vacia():
            dato = self.cola.get()
            if dato != elemento:
                nueva.put(dato)
            else:
                eliminado = True

        self.cola = nueva
        return eliminado

    def copiar_cola(self):
        nueva = Cola()
        for elemento in self.cola.queue:
            nueva.agregar(elemento)
        return nueva

    def contar(self):
        return self.cola.qsize()

    def numero_mayor(self):
        if not self.esta_vacia():
            return max(self.cola.queue)
        return "La cola está vacía"

    def mezclar(self):
        lista = list(self.cola.queue)
        random.shuffle(lista)
        self.destruir()
        for elemento in lista:
            self.agregar(elemento)


# ---------------- MENÚ ----------------

def menu():
    cola = Cola()

    while True:
        print("\n--- MENÚ COLA ---")
        print("1. Agregar elemento")
        print("2. Eliminar elemento (frente)")
        print("3. Mostrar frente")
        print("4. Mostrar final")
        print("5. Mostrar cola")
        print("6. Eliminar elemento específico")
        print("7. Contar elementos")
        print("8. Número mayor")
        print("9. Mezclar cola")
        print("10. Destruir cola")
        print("11. Copiar cola")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                valor = int(input("Ingrese el valor a agregar: "))
                cola.agregar(valor)
            except ValueError:
                print("Debe ingresar un número válido.")

        elif opcion == "2":
            print("Eliminado:", cola.eliminar())

        elif opcion == "3":
            print("Frente:", cola.mostrar_frente())

        elif opcion == "4":
            print("Final:", cola.mostrar_final())

        elif opcion == "5":
            print("Cola:", cola.mostrar_cola())

        elif opcion == "6":
            try:
                valor = int(input("Ingrese el valor a eliminar: "))
                if cola.eliminar_elemento(valor):
                    print("Elemento eliminado")
                else:
                    print("Elemento no encontrado")
            except ValueError:
                print("Debe ingresar un número válido.")

        elif opcion == "7":
            print("Cantidad:", cola.contar())

        elif opcion == "8":
            print("Número mayor:", cola.numero_mayor())

        elif opcion == "9":
            cola.mezclar()
            print("Cola mezclada")

        elif opcion == "10":
            cola.destruir()
            print("Cola destruida")

        elif opcion == "11":
            copia = cola.copiar_cola()
            print("Copia de la cola:", copia.mostrar_cola())

        elif opcion == "0":
            print("Saliendo...")
            break

        else:
            print("Opción inválida")


# ----------- INICIO DEL PROGRAMA -----------

if __name__ == "__main__":
    print("====================================")
    print("      PROGRAMA DE COLA (QUEUE)")
    print("====================================")
    print("Integrantes:")
    print("Tomas Garcia")
    print("Angel Daniel Cortes")
    print("====================================")

    menu()