from arbol_abb import ArbolBinarioBusqueda

class SistemaTechAccess:
    def __init__(self):
        self.usuarios = {}  # Diccionario principal: {id: {"nombre": str, "departamento": str, "permisos": set}}
        self.arbol_ids = ArbolBinarioBusqueda()
        self._cargar_datos_iniciales()

    def _cargar_datos_iniciales(self):
        """Carga los 10 registros iniciales definidos en la tabla del proyecto."""
        datos_iniciales = [
            (50, "Ana", "Desarrollo", {"Consultar", "Editar", "Desplegar"}),
            (30, "Carlos", "Administración", {"Consultar", "Administrar"}),
            (70, "María", "Soporte", {"Consultar", "Resolver"}),
            (20, "Luis", "Calidad", {"Consultar", "Probar"}),
            (40, "Sofía", "Desarrollo", {"Consultar", "Editar"}),
            (60, "Pedro", "Soporte", {"Consultar", "Resolver", "Reportar"}),
            (80, "Laura", "Calidad", {"Consultar", "Probar", "Reportar"}),
            (10, "Diego", "Desarrollo", {"Consultar", "Desplegar"}),
            (25, "Elena", "Administración", {"Consultar", "Administrar"}),
            (90, "Pablo", "Soporte", {"Consultar", "Resolver"}),
        ]
        for id_u, nombre, depto, permisos in datos_iniciales:
            self.usuarios[id_u] = {
                "nombre": nombre,
                "departamento": depto,
                "permisos": set(permisos)
            }
            self.arbol_ids.insertar(id_u)

    # --- OPERACIONES CRUD DE USUARIOS (DICCIONARIO + ABB) ---
    def registrar_usuario(self, id_usuario, nombre, departamento, permisos_lista):
        if id_usuario in self.usuarios:
            return False, f"ERROR: El ID {id_usuario} ya se encuentra registrado en el sistema."
        
        permisos_limpios = {p.strip().capitalize() for p in permisos_lista if p.strip()}
        self.usuarios[id_usuario] = {
            "nombre": nombre.strip(),
            "departamento": departamento.strip(),
            "permisos": permisos_limpios
        }
        self.arbol_ids.insertar(id_usuario)
        return True, f"ÉXITO: Usuario '{nombre}' (ID: {id_usuario}) registrado correctamente en Diccionario y ABB."

    def buscar_usuario(self, id_usuario):
        existe_arbol = self.arbol_ids.buscar(id_usuario)
        if existe_arbol and id_usuario in self.usuarios:
            return True, self.usuarios[id_usuario]
        return False, None

    def actualizar_usuario(self, id_usuario, nuevo_nombre=None, nuevo_depto=None):
        if id_usuario not in self.usuarios:
            return False, f"ERROR: No existe ningún usuario con el ID {id_usuario}."
        if nuevo_nombre:
            self.usuarios[id_usuario]["nombre"] = nuevo_nombre.strip()
        if nuevo_depto:
            self.usuarios[id_usuario]["departamento"] = nuevo_depto.strip()
        return True, f"ÉXITO: Datos del usuario ID {id_usuario} actualizados."

    def eliminar_usuario(self, id_usuario):
        if id_usuario not in self.usuarios:
            return False, f"ERROR: No se puede eliminar. El ID {id_usuario} no existe."
        nombre_eliminado = self.usuarios[id_usuario]["nombre"]
        del self.usuarios[id_usuario]
        self.arbol_ids.eliminar(id_usuario)
        return True, f"ÉXITO: Usuario '{nombre_eliminado}' (ID: {id_usuario}) eliminado del Diccionario y del Árbol ABB."

    # --- GESTIÓN DE PERMISOS (CONJUNTOS) ---
    def asignar_permiso(self, id_usuario, permiso):
        if id_usuario not in self.usuarios:
            return False, f"ERROR: El usuario con ID {id_usuario} no existe."
        permiso_fmt = permiso.strip().capitalize()
        if permiso_fmt in self.usuarios[id_usuario]["permisos"]:
            return False, f"AVISO: El usuario ID {id_usuario} ya posee el permiso '{permiso_fmt}' (no se permiten duplicados)."
        self.usuarios[id_usuario]["permisos"].add(permiso_fmt)
        return True, f"ÉXITO: Permiso '{permiso_fmt}' asignado al usuario ID {id_usuario}."

    def retirar_permiso(self, id_usuario, permiso):
        if id_usuario not in self.usuarios:
            return False, f"ERROR: El usuario con ID {id_usuario} no existe."
        permiso_fmt = permiso.strip().capitalize()
        if permiso_fmt not in self.usuarios[id_usuario]["permisos"]:
            return False, f"ERROR: El usuario ID {id_usuario} no tiene asignado el permiso '{permiso_fmt}'."
        self.usuarios[id_usuario]["permisos"].remove(permiso_fmt)
        return True, f"ÉXITO: Permiso '{permiso_fmt}' retirado del usuario ID {id_usuario}."

    def verificar_permiso(self, id_usuario, permiso):
        if id_usuario not in self.usuarios:
            return False, f"ERROR: El usuario con ID {id_usuario} no existe."
        permiso_fmt = permiso.strip().capitalize()
        tiene = permiso_fmt in self.usuarios[id_usuario]["permisos"]
        estado = "SÍ tiene" if tiene else "NO tiene"
        return True, f"Resultado: El usuario {self.usuarios[id_usuario]['nombre']} (ID {id_usuario}) {estado} el permiso '{permiso_fmt}'."

    def comparar_permisos(self, id1, id2):
        if id1 not in self.usuarios or id2 not in self.usuarios:
            return False, "ERROR: Uno o ambos IDs ingresados no existen en el sistema."
        
        p1 = self.usuarios[id1]["permisos"]
        p2 = self.usuarios[id2]["permisos"]
        u1_nombre = self.usuarios[id1]["nombre"]
        u2_nombre = self.usuarios[id2]["nombre"]

        comparacion = {
            "usuario_1": f"{u1_nombre} (ID {id1})",
            "permisos_1": p1,
            "usuario_2": f"{u2_nombre} (ID {id2})",
            "permisos_2": p2,
            "union": p1 | p2,
            "interseccion": p1 & p2,
            "diferencia_1_2": p1 - p2,
            "diferencia_2_1": p2 - p1,
            "diferencia_simetrica": p1 ^ p2
        }
        return True, comparacion

    # --- CONSULTAS Y REPORTES ---
    def obtener_por_departamento(self, departamento):
        depto_buscado = departamento.strip().lower()
        encontrados = []
        for id_u in self.arbol_ids.inorden():
            datos = self.usuarios[id_u]
            if datos["departamento"].lower() == depto_buscado:
                encontrados.append((id_u, datos))
        return encontrados

    def obtener_usuarios_ordenados(self):
        ids_ordenados = self.arbol_ids.inorden()
        return [(id_u, self.usuarios[id_u]) for id_u in ids_ordenados]

    def obtener_estadisticas(self):
        total_usuarios = len(self.usuarios)
        todos_permisos = set()
        conteo_deptos = {}

        for datos in self.usuarios.values():
            todos_permisos |= datos["permisos"]
            depto = datos["departamento"]
            conteo_deptos[depto] = conteo_deptos.get(depto, 0) + 1

        return {
            "total_usuarios": total_usuarios,
            "permisos_unicos": sorted(list(todos_permisos)),
            "total_permisos_unicos": len(todos_permisos),
            "por_departamento": conteo_deptos
        }