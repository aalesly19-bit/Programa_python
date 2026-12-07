# ============================================================
# Nombre del estudiante: Lesly Estefania Alfonso Acosta
# Grupo: 213022_485
# Programa: Ingenieria en IA y Ciencia de Datos
# Código Fuente: Autoría propia
# ============================================================


# Matriz del catálogo: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
catalogo = [
    ["Matrix", 1999, 8.7, "Ciencia ficción"],
    ["Parasite", 2019, 8.6, "Thriller"],
    ["Titanic", 1997, 7.9, "Romance"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Avatar", 2009, 7.8, "Ciencia ficción"],
    ["Coco", 2017, 8.4, "Animación"],
    ["La ciudad de las estrellas (La La Land)", 2016, 9.0, "Drama"],
    ["Cats", 2019, 3.5, "Musical"],
]


def filtrar_titulos(matriz, umbral_calificacion, anio_limite):
    """Devuelve los títulos con calificación >= umbral y año >= año límite."""
    resultado = []
    for titulo in matriz:
        anio = titulo[1]
        calificacion = titulo[2]
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            resultado.append(titulo)
    return resultado


def pedir_numero(mensaje, tipo, minimo, maximo):
    """Pide un número al usuario hasta que sea válido y esté dentro del rango."""
    while True:
        try:
            entrada = input(mensaje)
            if tipo is float:
                entrada = entrada.replace(",", ".")
            valor = tipo(entrada)
            if minimo <= valor <= maximo:
                return valor
            print(f"Ingresa un valor entre {minimo} y {maximo}.")
        except ValueError:
            print("Entrada no válida. Ingresa un número.")


# Criterios ingresados por el usuario
UMBRAL = pedir_numero("Ingresa la calificación mínima (1 a 10, ej. 8.5 o 8,5): ", float, 1, 10)
ANIO_LIMITE = pedir_numero("Ingresa el año límite (ej. 2015): ", int, 1888, 2100)

titulos_filtrados = filtrar_titulos(catalogo, UMBRAL, ANIO_LIMITE)

print(f"\nCriterios: calificación >= {UMBRAL} y año >= {ANIO_LIMITE}")

print(f"\nTotal de títulos que cumplen ambos criterios: {len(titulos_filtrados)}\n")

if titulos_filtrados:
    print("Títulos que cumplen ambos criterios:")
    for titulo in titulos_filtrados:
        print(f"- {titulo[0]} | Año: {titulo[1]} | Calificación: {titulo[2]} | Género: {titulo[3]}")

input("\nPresiona Enter para finalizar...")