from sistema_techaccess import SistemaTechAccess

def imprimir_separador():
    print("=" * 65)

def mostrar_usuario(id_u, datos):
    permisos_str = ", ".join(sorted(datos["permisos"])) if datos["permisos"] else "Sin permisos"
    print(f"  ID: {id_u:<4} | Nombre: {datos['nombre']:<10} | Depto: {datos['departamento']:<15} | Permisos: {{{permisos_str}}}")

def ejecutar_pruebas_automaticas(sistema):
    imprimir_separador()
    print("EJECUCIÓN DE LAS 12 PRUEBAS OBLIGATORIAS DEL SISTEMA")
    imprimir_separador()

    # Prueba 1
    print("\n[PRUEBA 1] Buscar el usuario 70:")
    ok, datos = sistema.buscar_usuario(70)
    if ok:
        mostrar_usuario(70, datos)

    # Prueba 2
    print("\n[PRUEBA 2] Buscar el usuario 99 (no existente):")
    ok, _ = sistema.buscar_usuario(99)
    print("  Resultado:", "Encontrado" if ok else "Usuario ID 99 no encontrado en el sistema.")

    # Prueba 3
    print("\n[PRUEBA 3] Registrar usuario 65, Roberto, Desarrollo, permisos Consultar y Editar:")
    _, msg = sistema.registrar_usuario(65, "Roberto", "Desarrollo", ["Consultar", "Editar"])
    print(" ", msg)

    # Prueba 4
    print("\n[PRUEBA 4] Intentar registrar nuevamente el ID 50:")
    _, msg = sistema.registrar_usuario(50, "Duplicado", "Calidad", ["Consultar"])
    print(" ", msg)

    # Prueba 5
    print("\n[PRUEBA 5] Asignar el permiso 'Reportar' al usuario 50:")
    _, msg = sistema.asignar_permiso(50, "Reportar")
    print(" ", msg)

    # Prueba 6
    print("\n[PRUEBA 6] Asignar nuevamente el permiso 'Consultar' al usuario 50:")
    _, msg = sistema.asignar_permiso(50, "Consultar")
    print(" ", msg)

    # Prueba 7
    print("\n[PRUEBA 7] Comparar permisos de usuarios 50 y 40 (4 operaciones):")
    ok, res = sistema.comparar_permisos(50, 40)
    if ok:
        print(f"  - {res['usuario_1']}: {res['permisos_1']}")
        print(f"  - {res['usuario_2']}: {res['permisos_2']}")
        print(f"  - Unión (Todos): {res['union']}")
        print(f"  - Intersección (Compartidos): {res['interseccion']}")
        print(f"  - Diferencia (Exclusivos ID 50): {res['diferencia_1_2']}")
        print(f"  - Diferencia Simétrica (No compartidos): {res['diferencia_simetrica']}")

    # Prueba 8
    print("\n[PRUEBA 8] Retirar el permiso 'Editar' del usuario 40:")
    _, msg = sistema.retirar_permiso(40, "Editar")
    print(" ", msg)

    # Prueba 9
    print("\n[PRUEBA 9] Mostrar los usuarios del departamento 'Desarrollo':")
    lista_depto = sistema.obtener_por_departamento("Desarrollo")
    for id_u, datos in lista_depto:
        mostrar_usuario(id_u, datos)

    # Prueba 10
    print("\n[PRUEBA 10] Eliminar al usuario 20 del diccionario y del árbol:")
    _, msg = sistema.eliminar_usuario(20)
    print(" ", msg)

    # Prueba 11
    print("\n[PRUEBA 11] Mostrar el recorrido Inorden final:")
    print("  Inorden:", sistema.arbol_ids.inorden())

    # Prueba 12
    print("\n[PRUEBA 12] Mostrar cantidad de usuarios y permisos únicos del sistema:")
    stats = sistema.obtener_estadisticas()
    print(f"  Total de usuarios activos: {stats['total_usuarios']}")
    print(f"  Permisos únicos en el sistema ({stats['total_permisos_unicos']}): {stats['permisos_unicos']}")
    imprimir_separador()

def menu():
    sistema = SistemaTechAccess()

    while True:
        print("\n" + "=" * 55)
        print("   TECHACCESS v1.0 - ADMINISTRACIÓN DE USUARIOS Y PERMISOS")
        print("=" * 55)
        print("1.  Registrar usuario")
        print("2.  Buscar usuario")
        print("3.  Actualizar usuario")
        print("4.  Eliminar usuario")
        print("5.  Asignar permiso")
        print("6.  Retirar permiso")
        print("7.  Verificar permiso")
        print("8.  Comparar permisos de usuarios")
        print("9.  Mostrar usuarios de departamentos")
        print("10. Mostrar usuarios ordenados por ID")
        print("11. Mostrar recorridos de árbol")
        print("12. Mostrar estadísticas del sistema")
        print("13. Salir")
        print("14. [EXTRA] Ejecutar suite automática de las 12 pruebas")
        print("-" * 55)

        opcion = input("Seleccione una opción (1-14): ").strip()

        if opcion == "1":
            try:
                id_u = int(input("Ingrese ID numérico del usuario: "))
                nombre = input("Ingrese nombre: ")
                depto = input("Ingrese departamento (Desarrollo/Soporte/Administración/Calidad): ")
                permisos_raw = input("Ingrese permisos separados por coma (ej. Consultar, Editar): ")
                permisos = permisos_raw.split(",")
                _, msg = sistema.registrar_usuario(id_u, nombre, depto, permisos)
                print(msg)
            except ValueError:
                print("ERROR: El ID debe ser un número entero.")

        elif opcion == "2":
            try:
                id_u = int(input("Ingrese ID a buscar: "))
                ok, datos = sistema.buscar_usuario(id_u)
                if ok:
                    mostrar_usuario(id_u, datos)
                else:
                    print(f"Usuario con ID {id_u} no encontrado.")
            except ValueError:
                print("ERROR: Ingrese un ID numérico válido.")

        elif opcion == "3":
            try:
                id_u = int(input("Ingrese ID del usuario a actualizar: "))
                nombre = input("Nuevo nombre (deje vacío para mantener actual): ")
                depto = input("Nuevo departamento (deje vacío para mantener actual): ")
                _, msg = sistema.actualizar_usuario(id_u, nombre, depto)
                print(msg)
            except ValueError:
                print("ERROR: Ingrese un ID numérico válido.")

        elif opcion == "4":
            try:
                id_u = int(input("Ingrese ID del usuario a eliminar: "))
                _, msg = sistema.eliminar_usuario(id_u)
                print(msg)
            except ValueError:
                print("ERROR: Ingrese un ID numérico válido.")

        elif opcion == "5":
            try:
                id_u = int(input("Ingrese ID del usuario: "))
                permiso = input("Ingrese permiso a asignar: ")
                _, msg = sistema.asignar_permiso(id_u, permiso)
                print(msg)
            except ValueError:
                print("ERROR: Ingrese un ID numérico válido.")

        elif opcion == "6":
            try:
                id_u = int(input("Ingrese ID del usuario: "))
                permiso = input("Ingrese permiso a retirar: ")
                _, msg = sistema.retirar_permiso(id_u, permiso)
                print(msg)
            except ValueError:
                print("ERROR: Ingrese un ID numérico válido.")

        elif opcion == "7":
            try:
                id_u = int(input("Ingrese ID del usuario: "))
                permiso = input("Ingrese permiso a verificar: ")
                _, msg = sistema.verificar_permiso(id_u, permiso)
                print(msg)
            except ValueError:
                print("ERROR: Ingrese un ID numérico válido.")

        elif opcion == "8":
            try:
                id1 = int(input("Ingrese ID del primer usuario: "))
                id2 = int(input("Ingrese ID del segundo usuario: "))
                ok, res = sistema.comparar_permisos(id1, id2)
                if ok:
                    print(f"\nComparación entre {res['usuario_1']} y {res['usuario_2']}:")
                    print(f"  1. Unión (Todos los permisos):          {res['union']}")
                    print(f"  2. Intersección (Permisos compartidos): {res['interseccion']}")
                    print(f"  3. Diferencia ({id1} - {id2}):            {res['diferencia_1_2']}")
                    print(f"  4. Diferencia ({id2} - {id1}):            {res['diferencia_2_1']}")
                    print(f"  5. Diferencia Simétrica (Exclusivos):   {res['diferencia_simetrica']}")
                else:
                    print(res)
            except ValueError:
                print("ERROR: Ingrese IDs numéricos válidos.")

        elif opcion == "9":
            depto = input("Ingrese nombre del departamento: ")
            encontrados = sistema.obtener_por_departamento(depto)
            if encontrados:
                print(f"\nUsuarios en el departamento '{depto}':")
                for id_u, datos in encontrados:
                    mostrar_usuario(id_u, datos)
            else:
                print(f"No se encontraron usuarios en el departamento '{depto}'.")

        elif opcion == "10":
            print("\nListado de usuarios ordenados por ID (Recorrido Inorden ABB):")
            for id_u, datos in sistema.obtener_usuarios_ordenados():
                mostrar_usuario(id_u, datos)

        elif opcion == "11":
            print("\nRecorridos del Árbol Binario de Búsqueda (ABB):")
            print(f"  - Inorden:     {sistema.arbol_ids.inorden()}")
            print(f"  - Preorden:    {sistema.arbol_ids.preorden()}")
            print(f"  - Postorden:   {sistema.arbol_ids.postorden()}")
            print(f"  - Por niveles: {sistema.arbol_ids.por_niveles()}")

        elif opcion == "12":
            stats = sistema.obtener_estadisticas()
            print("\nEstadísticas Generales de TechAccess:")
            print(f"  - Cantidad total de usuarios: {stats['total_usuarios']}")
            print(f"  - Permisos únicos ({stats['total_permisos_unicos']}): {stats['permisos_unicos']}")
            print("  - Usuarios por departamento:")
            for d, cant in stats["por_departamento"].items():
                print(f"      * {d}: {cant}")

        elif opcion == "13":
            print("Cerrando TechAccess v1.0. ¡Hasta pronto!")
            break

        elif opcion == "14":
            ejecutar_pruebas_automaticas(sistema)

        else:
            print("Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    menu()