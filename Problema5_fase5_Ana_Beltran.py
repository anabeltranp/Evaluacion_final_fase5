# Curso: Fundamentos de Programación (213022)
# Actividad: Fase 5 - Evaluación Final POA
# Problema 5: Cálculo de horas semanales y clasificación de jornada laboral
# Estudiante: Cristian Steven Albornoz


def evaluar_jornada_recurso(registro_recurso):
    """
    Calcula la suma total de horas semanales de un recurso y clasifica su jornada.

    Parámetros:
        registro_recurso (list): Lista con formato [Nombre, Lun, Mar, Mie, Jue, Vie]

    Retorna:
        tuple: (nombre, total_horas, clasificacion)
    """
    nombre = registro_recurso[0]

    # Sumar las horas de lunes (índice 1) a viernes (índice 5)
    total_horas = 0
    for i in range(1, len(registro_recurso)):
        total_horas += registro_recurso[i]

    # Clasificación según umbral de 40 horas semanales
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total_horas, clasificacion


def main():
    # Matriz de 4 recursos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Carlos Gómez", 8, 8, 9, 8, 10],    # Total: 43 horas -> Sobretiempo
        ["Laura Martínez", 8, 8, 8, 8, 8],   # Total: 40 horas -> Horario estándar
        ["Andrés Rojas", 7, 8, 7, 8, 6],     # Total: 36 horas -> Horario estándar
        ["Sofía Herrera", 9, 9, 8, 9, 8]     # Total: 43 horas -> Sobretiempo
    ]

    print("=" * 62)
    print("       REPORTE SEMANAL DE HORAS Y JORNADA LABORAL")
    print("=" * 62)
    print(f"{'Recurso':<20} | {'Total Horas':<13} | {'Clasificación'}")
    print("-" * 62)

    for recurso in matriz_horas:
        nombre, total_horas, clasificacion = evaluar_jornada_recurso(recurso)
        print(f"{nombre:<20} | {total_horas:<13} | {clasificacion}")

    print("=" * 62)


if __name__ == "__main__":
    main()
    print()
    input("Presiona Enter para cerrar el programa...")