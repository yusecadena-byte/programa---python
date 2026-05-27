"""
Programa: Videoteca Digital
Descripción:
Cuenta los títulos audiovisuales que cumplen con una
calificación mínima y un año de lanzamiento determinado.
"""

# Matriz con la información de los títulos
videoteca = [
    ["Interestelar", 2014, 9, "Ciencia ficción"],
    ["Barbie", 2023, 8, "Comedia"],
    ["Oppenheimer", 2023, 9, "Drama"],
    ["Encanto", 2021, 8, "Animación"],
    ["Avengers Endgame", 2019, 8, "Acción"],
    ["Duna", 2021, 9, "Ciencia ficción"],
    ["Intensamente 2", 2024, 8, "Animación"]
]


def contar_titulos(matriz, calificacion_minima, anio_limite):
    """
    Cuenta los títulos que cumplen con:
    - Calificación mayor o igual al mínimo.
    - Año mayor o igual al límite.
    """

    contador = 0

    for titulo in matriz:
        anio = titulo[1]
        calificacion = titulo[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


# Programa principal
try:
    anio_limite = int(input("Ingrese el año límite: "))
    calificacion_minima = int(input("Ingrese la calificación mínima: "))

    total = contar_titulos(
        videoteca,
        calificacion_minima,
        anio_limite
    )

    print("\nCantidad de títulos que cumplen los criterios:", total)

except ValueError:
    print("Error: Debe ingresar valores numéricos válidos.")
