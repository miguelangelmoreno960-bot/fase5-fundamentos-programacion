def contar_titulos_populares(catalogo, umbral_calicacion, anio_limite):
    """Función que cuenta cuántos títulos cumplen con el umbral de calificación y el año límite."""
    contador = 0
    for pelicula in catalogo:
        # pelicula[1] es el Año de lanzamiento, pelicula[2] es la Calificación
        anio = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= umbral_calicacion and anio >= anio_limite:
            contador += 1

    return contador


def main():
    # Matriz con al menos 7 títulos [Título, Año de lanzamiento, Calificación (1-10), Género]
    catalogo_videoteca = [
        ["Inception", 2010, 9, "Ciencia Ficción"],
        ["Interstellar", 2014, 9, "Ciencia Ficción"],
        ["The Dark Knight", 2008, 10, "Acción"],
        ["Parasite", 2019, 9, "Drama"],
        ["Dune: Part Two", 2024, 9, "Ciencia Ficción"],
        ["Tenet", 2020, 8, "Acción"],
        ["Oppenheimer", 2023, 9, "Drama"],
    ]

    # Criterios definidos
    umbral_calificacion = 9
    anio_limite = 2015

    # Llamada a la función
    total_cumplen = contar_titulos_populares(
        catalogo_videoteca, umbral_calificacion, anio_limite
    )

    # Salida de resultados
    print("=== REPORTE DE VIDEOTECA DIGITAL ===")
    print(f"Criterios de búsqueda:")
    print(f"- Calificación mínima requerida: {umbral_calificacion}")
    print(f"- Año de lanzamiento límite: {anio_limite}")
    print(
        f"\nTotal de títulos que cumplen con ambos criterios: {total_cumplen}"
    )


if __name__ == "__main__":
    main()