import ply.yacc as yacc
from lexico import tokens, lexer, lista_errores_lexicos, errores_lexicos_count
from reporte import generar_reporte

# --------------------
# Contadores globales
# --------------------
reporte = {
    "funciones": 0,
    "parametros_validos": 0,
    "parametros_invalidos": 0,
    "asignaciones_validas": 0,
    "asignaciones_invalidas": 0,
    "if_validos": 0,
    "if_invalidos": 0,
    "do_validos": 0,
    "do_invalidos": 0,
    "condiciones_validas": 0,
    "condiciones_invalidas": 0,
    "errores_lexicos": 0,
    "errores_sintacticos": []
}

# --------------------
# GRAMÁTICA
# --------------------

def p_programa(p):
    '''programa : funciones'''
    pass

def p_funciones(p):
    '''funciones : FUNCION_A parametros codigo FUNCION_C
                 | FUNCION_A parametros codigo FUNCION_C funciones'''
    reporte["funciones"] += 1

# --- PARÁMETROS ---
def p_parametros(p):
    'parametros : PARAMETROS_A lista_parametros PARAMETROS_C'
    pass

def p_lista_parametros(p):
    '''lista_parametros : parametro
                        | parametro COMA lista_parametros'''
    pass

def p_parametro(p):
    '''parametro : ID
                 | NUM'''
    reporte["parametros_validos"] += 1

# --- CÓDIGO ---
def p_codigo(p):
    '''codigo : CODIGO_A instrucciones CODIGO_C'''
    pass

def p_instrucciones(p):
    '''instrucciones : instruccion
                     | instruccion instrucciones'''
    pass

def p_instruccion(p):
    '''instruccion : asignacion
                   | if
                   | do'''
    pass

# --- ASIGNACIÓN ---
def p_asignacion(p):
    'asignacion : ID ASIG expresion_aritmetica PYC'
    reporte["asignaciones_validas"] += 1

def p_expresion_aritmetica(p):
    '''expresion_aritmetica : termino
                            | expresion_aritmetica SUMA termino
                            | expresion_aritmetica RESTA termino'''
    pass

def p_termino(p):
    '''termino : factor
               | termino MULT factor
               | termino DIV factor
               | termino MOD factor'''
    pass

def p_factor(p):
    '''factor : NUM
              | ID'''
    pass

# Mantén tu regla de valor simple para las condiciones
def p_valor(p):
    '''valor : NUM
             | ID'''
    pass
# --- IF ---
def p_if(p):
    'if : IF_A condicion codigo IF_C'
    reporte["if_validos"] += 1

# --- DO ---
def p_do(p):
    'do : DO_A codigo condicion DO_C'
    reporte["do_validos"] += 1

# --- CONDICIONES ---
def p_condicion(p):
    'condicion : CONDICION_A expresion CONDICION_C'
    reporte["condiciones_validas"] += 1

def p_expresion(p):
    '''expresion : valor OP_REL valor
                 | expresion OP_LOG expresion'''
    pass

# --- ERRORES ---
def p_error(p):
    if p:
        reporte["errores_sintacticos"].append(f"❌ Error sintáctico en token '{p.value}', línea {p.lineno}")
    else:
        reporte["errores_sintacticos"].append("❌ Error sintáctico: fin de archivo inesperado")

# --------------------
# CONSTRUIR PARSER
# --------------------
parser = yacc.yacc()

# --------------------
# FUNCIÓN PÚBLICA PARA ANALIZAR TEXTO
# --------------------
def analizar(texto):
    global reporte

    # Resetear los contadores
    for key in reporte.keys():
        if isinstance(reporte[key], list):
            reporte[key] = []
        else:
            reporte[key] = 0

    parser.parse(texto, lexer=lexer)

    reporte["errores_lexicos"] = len(lista_errores_lexicos)

    # Llamar al generador de reporte
    generar_reporte(reporte, lista_errores_lexicos)
