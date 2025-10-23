import ply.lex as lex

# ==================== CONTADORES GLOBALES (PARA REPORTE) ====================
errores_lexicos_count = 0
lista_errores_lexicos = []



# --------------------
# Tokens
# --------------------
tokens = (
    # Etiquetas de Apertura/Cierre
    'FUNCION_A', 'FUNCION_C',
    'PARAMETROS_A', 'PARAMETROS_C',
    'CODIGO_A', 'CODIGO_C',
    'IF_A', 'IF_C',
    'DO_A', 'DO_C',
    'CONDICION_A', 'CONDICION_C',

    # Identificadores y Números
    'ID', 'NUM',

    # Operadores y Delimitadores
    'ASIG', 'PYC', 'COMA',
    'SUMA', 'RESTA', 'MULT', 'DIV', 'MOD',
    'OP_REL', 'OP_LOG',
)
# Etiquetas primero


def t_FUNCION_A(t):
    r'<funcion>'
    return t

def t_FUNCION_C(t):
    r'</funcion>'
    return t

def t_PARAMETROS_A(t):
    r'<parametros>'
    return t

def t_PARAMETROS_C(t):
    r'</parametros>'
    return t

def t_CODIGO_A(t):
    r'<codigo>'
    return t

def t_CODIGO_C(t):
    r'</codigo>'
    return t

def t_IF_A(t):
    r'<if>'
    return t

def t_IF_C(t):
    r'</if>'
    return t

def t_DO_A(t):
    r'<do>'
    return t

def t_DO_C(t):
    r'</do>'
    return t

def t_CONDICION_A(t):
    r'<condicion>'
    return t

def t_CONDICION_C(t):
    r'</condicion>'
    return t

# Luego operadores
t_OP_REL = r'(>=|<=|==|!=|>|<)'
t_OP_LOG = r'(&&|\|\|)'
t_SUMA   = r'\+'
t_RESTA  = r'-'
t_MULT   = r'\*'
t_DIV    = r'/'
t_MOD    = r'%'
t_ASIG   = r'='
t_PYC    = r';'
t_COMA   = r','

# --------------------
# Ignorar espacios y tabs
# --------------------
t_ignore = ' \t\r'

# --------------------
# Identificadores
# --------------------
def t_ID(t):
    r'[a-zA-Z][_a-zA-Z0-9]*'
    return t


# --------------------
# Números (enteros)
# --------------------
def t_NUM(t):
    r'\d+'
    t.value = int(t.value)
    return t

# --------------------
# Contar líneas
# --------------------
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# --------------------
# Manejo de errores léxicos
# --------------------
def t_error(t):
    print(f"❌ Error léxico: carácter ilegal '{t.value[0]}' en línea {t.lineno}")
    t.lexer.skip(1)

# --------------------
# Construir lexer
# --------------------
lexer = lex.lex()
def probar_lexer(texto):
    lexer.input(texto)
    print("\n--- Tokens detectados ---")
    while True:
        tok = lexer.token()
        if not tok:
            break
        print(f"Tipo: {tok.type}, Valor: {tok.value}, Línea: {tok.lineno}")

# --------------------
# Para probar directamente
# --------------------
##if __name__ == "__main__":
##    prueba = """<funcion>
##<parametros>x, y, 10</parametros>
""" <codigo>
x = 5;
y = 20;
</codigo>
</funcion>
probar_lexer(prueba) """""