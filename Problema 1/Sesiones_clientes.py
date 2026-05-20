# ==========================================
# CONSTANTES (Lógica de Negocio)
# ==========================================
# Definimos los límites como constantes para que el código sea limpio y fácil de mantener

DURACION_ALTA = 180
CLICS_ALTO = 8
DURACION_BAJA = 60
CLICS_BAJO = 3

# ==========================================
# DATOS INICIALES (Estructura de Arreglo / Matriz)
# ==========================================
# Una matriz en Python se representa como una lista de listas.
# Formato de cada fila: [ID Cliente, Duración (segundos), Eventos Clics]

sesiones_clientes = [
    [101, 200, 10],  # Alto (Duración > 180 y Clics > 8)
    [102, 45, 2],    # Bajo (Duración < 60 o Clics < 3)
    [103, 120, 5],   # Medio (Caso por descarte)
    [104, 30, 9],    # Bajo (Cumple Clics pero Duración < 60)
    [105, 210, 4]    # Medio (Tiene mucha duración pero no suficientes clics para ser Alto)
]

# ==========================================
# MÓDULO / FUNCIÓN
# ==========================================
def evaluar_compromiso(duracion, clics):
    """
    Evalúa el nivel de compromiso de una sesión basándose en su duración y clics.
    Devuelve: "Alto", "Bajo" o "Medio"
    """
    # Estructura de Control Condicional (Lógica de negocio)
    
    # 1. Clasificar como "Alto" (si Duración > 180s Y Clics > 8)
    if duracion > DURACION_ALTA and clics > CLICS_ALTO:
        return "Alto"
    
    # 2. Clasificar como "Bajo" (si Duración < 60s O Clics < 3)
    elif duracion < DURACION_BAJA or clics < CLICS_BAJO:
        return "Bajo"
    
    # 3. Clasificar como "Medio" en todos los demás casos
    else:
        return "Medio"

# ==========================================
# GENERAR INFORME (Estructura Repetitiva)
# ==========================================
print("=========================================")
print("     INFORME DE COMPROMISO DE SESIONES   ")
print("=========================================")
print(f"{'ID Cliente':<12} | {'Clasificación Final':<15}")
print("-----------------------------------------")

# Usamos un bucle FOR para recorrer nuestra matriz fila por fila
for sesion in sesiones_clientes:
    # Asignamos las variables correspondientes a cada columna de la fila actual
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    
    # Llamamos a la función para obtener la clasificación de esta sesión
    clasificacion = evaluar_compromiso(duracion, clics)
    
    # Imprimimos la fila del informe formateada
    print(f"{id_cliente:<12} | {clasificacion:<15}")

print("=========================================")