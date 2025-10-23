import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sintaxis import analizar  # ✅ Importa la función analizar

# ----------------------------
# Cambia esta ruta según tu archivo
# ----------------------------
archivo_ruta = "/home/pedrix/archivos_prueba/archivo9.txt"

def leer_archivo(ruta_archivo):
    """Lee todo el contenido de un archivo de texto"""
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"❌ No se encontró el archivo: {ruta_archivo}")
        return ""
    except Exception as e:
        print(f"❌ Error al leer el archivo: {e}")
        return ""

def main():
    codigo = leer_archivo(archivo_ruta)
    
    if codigo:
        print("📂 Código cargado:")
        print(codigo)
        print("\n🔍 Analizando...\n")
        analizar(codigo)  # ✅ Esto parsea Y genera el reporte automáticamente
    else:
        print("❌ No se pudo procesar ningún código.")

if __name__ == "__main__":
    main()