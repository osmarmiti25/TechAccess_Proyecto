from collections import deque

class NodoABB:
    def __init__(self, id_usuario):
        self.id = id_usuario
        self.izquierda = None
        self.derecha = None


class ArbolBinarioBusqueda:
    def __init__(self):
        self.raiz = None

    def insertar(self, id_usuario):
        """Inserta un ID en el árbol manteniendo la propiedad ABB."""
        if self.raiz is None:
            self.raiz = NodoABB(id_usuario)
        else:
            self._insertar_recursivo(self.raiz, id_usuario)

    def _insertar_recursivo(self, nodo_actual, id_usuario):
        if id_usuario < nodo_actual.id:
            if nodo_actual.izquierda is None:
                nodo_actual.izquierda = NodoABB(id_usuario)
            else:
                self._insertar_recursivo(nodo_actual.izquierda, id_usuario)
        elif id_usuario > nodo_actual.id:
            if nodo_actual.derecha is None:
                nodo_actual.derecha = NodoABB(id_usuario)
            else:
                self._insertar_recursivo(nodo_actual.derecha, id_usuario)

    def buscar(self, id_usuario):
        """Busca un ID en el árbol. Retorna True si existe, False si no."""
        return self._buscar_recursivo(self.raiz, id_usuario)

    def _buscar_recursivo(self, nodo_actual, id_usuario):
        if nodo_actual is None:
            return False
        if id_usuario == nodo_actual.id:
            return True
        elif id_usuario < nodo_actual.id:
            return self._buscar_recursivo(nodo_actual.izquierda, id_usuario)
        else:
            return self._buscar_recursivo(nodo_actual.derecha, id_usuario)

    def eliminar(self, id_usuario):
        """Elimina un ID del árbol manteniendo su estructura válida."""
        self.raiz = self._eliminar_recursivo(self.raiz, id_usuario)

    def _eliminar_recursivo(self, nodo_actual, id_usuario):
        if nodo_actual is None:
            return nodo_actual

        if id_usuario < nodo_actual.id:
            nodo_actual.izquierda = self._eliminar_recursivo(nodo_actual.izquierda, id_usuario)
        elif id_usuario > nodo_actual.id:
            nodo_actual.derecha = self._eliminar_recursivo(nodo_actual.derecha, id_usuario)
        else:
            # Caso 1: Nodo sin hijos o con un solo hijo
            if nodo_actual.izquierda is None:
                return nodo_actual.derecha
            elif nodo_actual.derecha is None:
                return nodo_actual.izquierda

            # Caso 2: Nodo con dos hijos (buscar sucesor inorden)
            sucesor = self._minimo_valor(nodo_actual.derecha)
            nodo_actual.id = sucesor.id
            nodo_actual.derecha = self._eliminar_recursivo(nodo_actual.derecha, sucesor.id)

        return nodo_actual

    def _minimo_valor(self, nodo):
        actual = nodo
        while actual.izquierda is not None:
            actual = actual.izquierda
        return actual

    # --- RECORRIDOS ---
    def inorden(self):
        resultado = []
        self._inorden_rec(self.raiz, resultado)
        return resultado

    def _inorden_rec(self, nodo, resultado):
        if nodo:
            self._inorden_rec(nodo.izquierda, resultado)
            resultado.append(nodo.id)
            self._inorden_rec(nodo.derecha, resultado)

    def preorden(self):
        resultado = []
        self._preorden_rec(self.raiz, resultado)
        return resultado

    def _preorden_rec(self, nodo, resultado):
        if nodo:
            resultado.append(nodo.id)
            self._preorden_rec(nodo.izquierda, resultado)
            self._preorden_rec(nodo.derecha, resultado)

    def postorden(self):
        resultado = []
        self._postorden_rec(self.raiz, resultado)
        return resultado

    def _postorden_rec(self, nodo, resultado):
        if nodo:
            self._postorden_rec(nodo.izquierda, resultado)
            self._postorden_rec(nodo.derecha, resultado)
            resultado.append(nodo.id)

    def por_niveles(self):
        if not self.raiz:
            return []
        resultado = []
        cola = deque([self.raiz])
        while cola:
            nodo = cola.popleft()
            resultado.append(nodo.id)
            if nodo.izquierda:
                cola.append(nodo.izquierda)
            if nodo.derecha:
                cola.append(nodo.derecha)
        return resultado