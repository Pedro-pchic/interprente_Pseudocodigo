
import ply.lex as lex

# --- CONTADORES GLOBALES (PARA EL REPORTE) ---
errores_lexicos_count = 0
lista_errores_lexicos = []

# --- 1. Definición de Tokens ---
tokens = (
    # Etiquetas de Apertura/Cierre
    'FUNCION_A', 'FUNCION_C',
    'PARAMETROS_A', 'PARAMETROS_C',
    'CODIGO_A', 'CODIGO_C',
    'IF_A', 'IF_C',
    'DO_A', 'DO_C',
    'CONDICION_A', 'CONDICION_C',

    # Identificadores y Constantes
    'ID', 'NUM',

    # Operadores y Delimitadores
    'ASIG', 'PYC', 'COMA',
    'OP_REL', 'OP_LOG',
)

# ----------------------------------------------------
# --- 2. Reglas de Expresiones Regulares con t_ ---
# ----------------------------------------------------

# --- Etiquetas de Apertura/Cierre ---
t_FUNCION_A    = r'<funcion>'
t_FUNCION_C    = r'</funcion>'
t_PARAMETROS_A = r'<parametros>'
t_PARAMETROS_C = r'</parametros>'
t_CODIGO_A     = r'<code>'
t_CODIGO_C     = r'</code>'
t_IF_A         = r'<if>'
t_IF_C         = r'</if>'
t_DO_A         = r'<do>'
t_DO_C         = r'</do>'
t_CONDICION_A  = r'<condicion>'
t_CONDICION_C  = r'</condicion>'

# --- Operadores y Delimitadores ---
t_ASIG = r'='
t_PYC = r';'
t_COMA = r','
t_OP_REL = r'(>|<|>=|<=|==|!=)'
t_OP_LOG = r'(&&|\|\|)' # Escapar el pipe (|) es crucial para OR lógico

# ----------------------------------------------------
# --- 3. Reglas para Identificadores, Números y Saltos de Línea (Funciones) ---
# ----------------------------------------------------

# Identificadores: Letra/guion bajo, seguido de letras/números/guion bajo
def t_ID(t):
    r'[a-zA-Z][_a-zA-Z0-9]*'
    return t

# Números (Enteros)
def t_NUM(t):
    r'\d+'
    t.value = int(t.value) # Convierte el valor a tipo 'int'
    return t

# Contar líneas: Incrementa el contador de líneas del lexer.
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# ----------------------------------------------------
# --- 4. Caracteres Ignorados y Manejo de Errores ---
# ----------------------------------------------------

# Ignorar espacios en blanco, tabulaciones y retornos de carro
t_ignore = ' \t\r'

# Manejo de Errores Léxicos (con cálculo de columna)
def t_error(t):
    global errores_lexicos_count
    
    # Calcular la columna (posición relativa dentro de la línea)
    last_cr = t.lexer.lexdata.rfind('\n', 0, t.lexpos)
    if last_cr < 0:
        last_cr = -1 # Ajuste para que la columna sea 1
    columna = (t.lexpos - last_cr) 

    errores_lexicos_count += 1
    error_msg = f"Error léxico: Carácter no reconocido '{t.value[0]}' en línea {t.lineno}, columna {columna}"
    lista_errores_lexicos.append(error_msg)
    t.lexer.skip(1) # Avanza un carácter para evitar bucles infinitos

# Construir el lexer
lexer = lex.lex()
