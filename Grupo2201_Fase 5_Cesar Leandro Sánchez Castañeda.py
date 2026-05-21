# =============================================================================
# NOMBRE: Cesar Leandro Sánchez Castañeda
# CURSO: Fundamentos de Programación (Código: 213022)
# FASE 5: Evaluación Final POA
# PROBLEMA 1: Evaluación del Nivel de Compromiso de Clientes
# =============================================================================

# MÓDULO 1: Función para evaluar la lógica de negocio
def clasificar_compromiso(duracion, clics):
    """
    Esta función recibe la duración y los clics de una sesión
    y retorna la clasificación correspondiente según las reglas.
    """
    # Regla 1: Alto (Duración > 180 Y Clics > 8)
    if duracion > 180 and clics > 8:
        return "Alto"
    
    # Regla 2: Bajo (Duración < 60 O Clics < 3)
    elif duracion < 60 or clics < 3:
        return "Bajo"
    
    # Regla 3: Medio (Cualquier otro caso)
    else:
        return "Medio"


# MÓDULO 2: Función principal para controlar los datos y el informe
def generar_informe_compromiso():
    # Definición de la Matriz con al menos 5 filas de datos de prueba
    # Formato de cada fila: [ID Cliente, Duración (segundos), Eventos Clics]
    matriz_sesiones = [
        ["Cliente-01", 240, 12],  # Evaluará: Alto (240 > 180 y 12 > 8)
        ["Cliente-02", 45, 5],    # Evaluará: Bajo (45 < 60)
        ["Cliente-03", 120, 2],   # Evaluará: Bajo (2 < 3 clics)
        ["Cliente-04", 150, 6],   # Evaluará: Medio (No cumple las anteriores)
        ["Cliente-05", 210, 9]    # Evaluará: Alto (210 > 180 y 9 > 8)
    ]
    
    # Diseño estético del encabezado del informe en la terminal
    print("=" * 45)
    print("      INFORME DE COMPROMISO DE CLIENTES      ")
    print("=" * 45)
    print(f"{'ID Cliente':<15}{'Clasificación final':<20}")
    print("-" * 45)
    
    # Ciclo 'for' para recorrer la matriz fila por fila
    for fila in matriz_sesiones:
        # Extracción de datos de las columnas de la fila actual
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        
        # Llamamos al Módulo 1 pasándole la duración y los clics
        resultado = clasificar_compromiso(duracion, clics)
        
        # Mostramos los datos formateados y alineados en columnas
        print(f"{id_cliente:<15}{resultado:<20}")
        
    print("=" * 45)


# Punto de partida que ejecuta el programa al abrir el archivo
if __name__ == "__main__":
    generar_informe_compromiso()