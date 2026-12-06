# Curso: Fundamentos de Programación (213022)
# Nombre:Deyly Dalieth Rey Africano
# Fase 5 - Evaluación Final POA
# Problema 5: Total de horas semanales y clasificación de jornada laboral


def calcular_y_clasificar_jornada(horas_dias: list) -> tuple:
    """
    Calcula el total de horas semanales a partir de los valores de lunes a viernes
    y clasifica la jornada como 'Sobretiempo' si supera las 40 horas,
    o 'Horario estándar' si no excede ese umbral.
    """
    total_horas = sum(horas_dias)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def generar_reporte_jornada(equipo: list) -> None:
    """
    Recorre la matriz de recursos e imprime el nombre, el total de horas
    semanales trabajadas y la clasificación de su jornada laboral.
    """
    print("=" * 68)
    print(f"{'RECURSO':<22} | {'TOTAL HORAS':>12} | {'CLASIFICACIÓN':<24}")
    print("=" * 68)

    for recurso in equipo:
        nombre = recurso[0]
        horas_lunes_a_viernes = recurso[1:6]

        total_horas, clasificacion = calcular_y_clasificar_jornada(horas_lunes_a_viernes)
        print(f"{nombre:<22} | {total_horas:>10} h | {clasificacion:<24}")

    print("=" * 68)


def main():
    # Matriz de 4 recursos:
    # [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    equipo = [
        ["Ana Gómez", 8, 8, 8, 8, 8],       # 40 h -> Horario estándar
        ["Carlos Ruiz", 9, 8, 9, 8, 8],     # 42 h -> Sobretiempo
        ["Laura Pérez", 7.5, 8, 8, 7.5, 7], # 38 h -> Horario estándar
        ["Diego Mora", 8, 9, 8.5, 9, 8.5],   # 43 h -> Sobretiempo
    ]

    generar_reporte_jornada(equipo)


if __name__ == "__main__":
    main()
