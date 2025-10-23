from lexico import errores_lexicos_count
def generar_reporte(reporte, errores_lexicos):
    print("\n--- REPORTE DE VALIDACIÓN ---")
    print(f"Funciones: {reporte['funciones']}")
    print(f"Parámetros válidos: {reporte['parametros_validos']}")
    print(f"Parámetros inválidos: {reporte['parametros_invalidos']}")
    print(f"Asignaciones válidas: {reporte['asignaciones_validas']}")
    print(f"Asignaciones inválidas: {reporte['asignaciones_invalidas']}")
    print(f"If válidos: {reporte['if_validos']}")
    print(f"If inválidos: {reporte['if_invalidos']}")
    print(f"Do válidos: {reporte['do_validos']}")
    print(f"Do inválidos: {reporte['do_invalidos']}")
    print(f"Condiciones válidas: {reporte['condiciones_validas']}")
    print(f"Condiciones inválidas: {reporte['condiciones_invalidas']}")
    print(f"Errores léxicos: {reporte['errores_lexicos']}")
    print(f"Errores sintácticos: {len(reporte['errores_sintacticos'])}")
    print("--------------------------------")

    if errores_lexicos:
        print("\nDetalles de errores léxicos:")
        for err in errores_lexicos:
            print(f"  {err}")

    if reporte["errores_sintacticos"]:
        print("\nDetalles de errores sintácticos:")
        for err in reporte["errores_sintacticos"]:
            print(f"  {err}")



