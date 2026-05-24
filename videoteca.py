============================================
# Andres Felipe Parra Castelblanco
# Grupo: 213022_393
# Programa: Ingenieria de Sistemas 
# Código fuente: Autoría propia
# ============================================

# Matriz: [Título, Año de Lanzamiento, Calificación, Género]

videos = [
    ["Avatar", 2009, 8, "Ciencia Ficción"],
    ["Duna", 2021, 9, "Ciencia Ficción"],
    ["Joker", 2019, 8, "Drama"],
    ["Oppenheimer", 2023, 9, "Drama"],
    ["Encanto", 2021, 7, "Animación"],
    ["Top Gun Maverick", 2022, 8, "Acción"],
    ["The Batman", 2022, 8, "Acción"]
]

# Función para contar títulos que cumplen los criterios
def contar_titulos(matriz, umbral_calificacion, anio_limite):
    contador = 0

    for titulo in matriz:
        if titulo[2] >= umbral_calificacion and titulo[1] >= anio_limite:
            contador += 1

    return contador

# Datos de prueba
umbral = 8
anio_limite = 2020

# Llamado a la función
resultado = contar_titulos(videos, umbral, anio_limite)

# Salida
print("Cantidad de títulos que cumplen los criterios:", resultado)

input("\nPresione Enter para cerrar el programa...")
