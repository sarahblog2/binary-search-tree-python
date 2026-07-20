class Nodo:
    def __init__(self, valor):
        self.valor = valor  
        self.izquierda = None  
        self.derecha = None  

class ArbolBinario:
    def __init__(self):
        self.raiz = None  

    def insertar(self, valor):
        nuevo_nodo = Nodo(valor)
        if self.raiz is None:
            self.raiz = nuevo_nodo  
        else:
            actual = self.raiz
            while True:
                if valor < actual.valor:
                    if actual.izquierda is None:
                        actual.izquierda = nuevo_nodo
                        break
                    actual = actual.izquierda
                else:
                    if actual.derecha is None:
                        actual.derecha = nuevo_nodo
                        break
                    actual = actual.derecha

    def recorrido_preorden_pila(self):
        if self.raiz is None:
            print("El árbol está vacío.")
            return

        pila = [self.raiz]  
        print("\n RECORRIDO PREORDEN DEL ÁRBOL ")
        
        while pila:
            nodo_actual = pila.pop()  
            print(f"Visitando nodo: {nodo_actual.valor}")
            
            if nodo_actual.derecha:
                pila.append(nodo_actual.derecha)
            if nodo_actual.izquierda:
                pila.append(nodo_actual.izquierda)
            
            pila_pendientes = [n.valor for n in pila]
            print(f"Nodos pendientes por visitar: {pila_pendientes}")

arbol = ArbolBinario()
while True:
    try:
        n = int(input("Ingrese la cantidad de nodos: "))
        if n > 0:
            break
        else:
            print("Por favor, ingrese un número mayor a 0.")
    except ValueError:
        print("Entrada inválida. Ingrese un número entero.")

for i in range(n):
    while True:
        try:
            valor = int(input(f"Ingrese el valor para el nodo {i + 1}: "))
            arbol.insertar(valor)
            break
        except ValueError:
            print("Entrada inválida. Ingrese un número entero.")

print("\n RECORRIDO DEL ÁRBOL EN PREORDEN ")
arbol.recorrido_preorden_pila()
