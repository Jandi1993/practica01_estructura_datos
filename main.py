from modelos import GestorAsociacion, RegistroAporte


def leer_estado_booleano(mensaje: str) -> bool:
    while True:
        entrada = input(mensaje).strip().lower()
        if entrada in ("s", "si", "sí", "1", "true", "al dia", "al día"):
            return True
        if entrada in ("n", "no", "0", "false", "pendiente"):
            return False
        print("Entrada no válida. Escriba 'S' para Al día o 'N' para Pendiente.")


def leer_entero_rango(mensaje: str, minimo: int, maximo: int) -> int:
    while True:
        texto = input(mensaje).strip()
        try:
            numero = int(texto)  # Conversión explícita de str a int
            if minimo <= numero <= maximo:
                return numero
            print(f"Ingrese un número entero entre {minimo} y {maximo}.")
        except ValueError:
            print("Error: debe ingresar un número entero válido.")


def leer_real_positivo(mensaje: str) -> float:
    while True:
        texto = input(mensaje).strip().replace(",", ".")
        try:
            monto = float(texto)  # Conversión explícita de str a float
            if monto > 0:
                return monto
            print("Error: el valor debe ser mayor que 0.")
        except ValueError:
            print("Error: ingrese un valor numérico real válido (ejemplo: 25.50).")


def opcion_registrar(gestor: GestorAsociacion) -> None:
    print("\n--- REGISTRAR APORTE ---")
    try:
        cedula = input("Cédula (10 dígitos): ")
        nombres = input("Nombres y apellidos: ")
        cargo = input("Cargo en la asociación: ")
        mes_num = leer_entero_rango("Mes (1=Enero ... 12=Diciembre): ", 1, 12)
        valor = leer_real_positivo("Valor del aporte ($): ")
        al_dia = leer_estado_booleano("¿Está al día? (S/N): ")

        # Conversión de mes_num (1..12) a índice base 0 (0..11)
        registro = RegistroAporte(
            cedula=cedula,
            nombres=nombres,
            cargo=cargo,
            mes_indice=mes_num - 1,
            valor_aporte=valor,
            al_dia=al_dia,
        )
        gestor.registrar_aporte(registro)
        print("✔️ Aporte registrado correctamente.")
    except ValueError as exc:
        print(f"✖️ Error de validación: {exc}")


def opcion_visualizar(gestor: GestorAsociacion) -> None:
    print("\n--- LISTADO DE APORTES REGISTRADOS ---")
    registros = gestor.listar_registros()
    if not registros:
        print("No hay registros ingresados todavía.")
        return

    for i, reg in enumerate(registros, start=1):
        print(f"{i}. {reg}")


def opcion_consultar(gestor: GestorAsociacion) -> None:
    print("\n--- CONSULTAR POR CRITERIO ---")
    if gestor.total_registros == 0:
        print("No hay registros para consultar.")
        return

    print("1. Por cédula")
    print("2. Por nombre del integrante")
    print("3. Por estado (Al día / Pendiente)")
    print("4. Por mes")
    criterio = input("Seleccione un criterio (1-4): ").strip()

    if criterio not in ("1", "2", "3", "4"):
        print("Criterio no válido.")
        return

    valor = input("Ingrese el valor a buscar: ")
    hallazgos = gestor.consultar_por_criterio(criterio, valor)

    if not hallazgos:
        print("No se encontraron coincidencias.")
    else:
        print(f"Se encontraron {len(hallazgos)} coincidencia(s):")
        for item in hallazgos:
            print(" -", item)


def opcion_reporte_resumen(gestor: GestorAsociacion) -> None:
    print("\n--- MATRIZ Y REPORTE DE RESUMEN (INTEGRANTE x MES) ---")
    datos = gestor.obtener_matriz_y_estadisticas()
    if datos is None:
        print("No hay datos suficientes para generar el reporte.")
        return

    meses_cortos = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
    encabezado = f"{'Integrante':<20} | " + " | ".join(f"{m:>6}" for m in meses_cortos) + f" | {'Total':>8} | {'Promedio':>8}"
    print(encabezado)
    print("-" * len(encabezado))

    for idx, nombre in enumerate(datos["integrantes"]):
        fila_str = " | ".join(f"{datos['matriz'][idx][c]:>6.2f}" for c in range(12))
        total_int = datos["totales_integrante"][idx]
        prom_int = datos["promedios_integrante"][idx]
        print(f"{nombre:<20} | {fila_str} | {total_int:>8.2f} | {prom_int:>8.2f}")

    print("-" * len(encabezado))
    totales_mes_str = " | ".join(f"{m:>6.2f}" for m in datos["totales_mes"])
    print(f"{'TOTAL POR MES':<20} | {totales_mes_str} | {datos['total_general']:>8.2f} | {'-':>8}")


def mostrar_menu() -> None:
    print("\n==========================================")
    print("  SISTEMA DE APORTES - ASOCIACIÓN")
    print("==========================================")
    print("1. Registrar aporte")
    print("2. Visualizar todos los registros")
    print("3. Consultar por un criterio")
    print("4. Mostrar matriz y reporte de resumen")
    print("5. Salir")


def main() -> None:
    gestor = GestorAsociacion()
    while True:
        mostrar_menu()
        opcion = input("Elija una opción (1-5): ").strip()

        if opcion == "1":
            opcion_registrar(gestor)
        elif opcion == "2":
            opcion_visualizar(gestor)
        elif opcion == "3":
            opcion_consultar(gestor)
        elif opcion == "4":
            opcion_reporte_resumen(gestor)
        elif opcion == "5":
            print("Saliendo del sistema. ¡Hasta pronto!")
            break
        else:
            print("Opción inválida. Seleccione un número del 1 al 5.")


if __name__ == "__main__":
    main()