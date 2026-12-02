"""Datos de ejemplo. Se guardan solo la primera vez que se ejecuta el programa.

Las asignaturas (código, nombre y créditos) son de la malla de Ciencias de la
Computación de la UNAL, sede Bogotá (Acuerdo 487 de 2022). Lo demás es ficticio.
El orden de cada registro está explicado en config.py.
"""


def usuarios_iniciales():
    """Devuelve los 4 docentes y 7 estudiantes de prueba."""
    return [
        ["mrodriguez", "Marta Rodríguez", "docente"],
        ["jcastillo", "Jorge Castillo", "docente"],
        ["lnieto", "Lucía Nieto", "docente"],
        ["aherrera", "Andrés Herrera", "docente"],
        ["lmartinez", "Laura Martínez", "estudiante"],
        ["jperez", "Juan Pérez", "estudiante"],
        ["vcastro", "Valentina Castro", "estudiante"],
        ["sramirez", "Sofía Ramírez", "estudiante"],
        ["dtorres", "Daniel Torres", "estudiante"],
        ["mgomez", "Mateo Gómez", "estudiante"],
        ["nvargas", "Natalia Vargas", "estudiante"],
    ]


def asignaturas_iniciales():
    """Devuelve las 15 asignaturas del plan de estudios."""
    # Las 3 optativas tienen prerrequisitos de simulación (verificados = False).
    return [
        # Semestre 1
        ["2015168", "Fundamentos de matemáticas", 4, 1, "obligatoria",
         [], True, ["MAT"]],
        ["2016377", "Cálculo diferencial en una variable", 4, 1, "obligatoria",
         [], True, ["MAT", "CIEN"]],
        ["2026573", "Introducción a las ciencias de la computación y a la programación",
         3, 1, "obligatoria", [], True, ["SW", "CIEN"]],
        # Semestre 2
        ["2015181", "Sistemas numéricos", 4, 2, "obligatoria",
         ["2015168"], True, ["MAT"]],
        ["2015556", "Cálculo integral en una variable", 4, 2, "obligatoria",
         ["2016377"], True, ["MAT", "CIEN"]],
        ["2015555", "Álgebra lineal básica", 4, 2, "obligatoria",
         [], True, ["MAT", "DAT", "IA"]],
        ["2016375", "Programación orientada a objetos", 3, 2, "obligatoria",
         ["2026573"], True, ["SW"]],
        # Semestre 3
        ["2015178", "Probabilidad", 4, 3, "obligatoria",
         ["2015556"], True, ["DAT", "IA", "MAT"]],
        ["2016699", "Estructuras de datos", 3, 3, "obligatoria",
         ["2016375"], True, ["SW"]],
        # Semestre 4
        ["2016696", "Algoritmos", 3, 4, "obligatoria",
         ["2016699"], True, ["SW", "IA"]],
        # Semestre 5
        ["2016698", "Elementos de computadores", 3, 5, "obligatoria",
         ["2026573"], True, ["SIS"]],
        ["2027631", "Introducción a la inteligencia artificial", 3, 5, "optativa",
         ["2016696", "2015178"], False, ["IA", "DAT"]],
        # Semestre 6
        ["2016707", "Sistemas operativos", 3, 6, "obligatoria",
         ["2016698"], True, ["SIS", "SEG"]],
        # Semestre 7
        ["2027311", "Introducción a la criptografía y a la teoría de información",
         4, 7, "optativa", ["2015178", "2015181"], False, ["SEG", "MAT"]],
        # Semestre 8
        ["2028836", "Álgebra lineal numérica", 4, 8, "optativa",
         ["2015555", "2026573"], False, ["CIEN", "DAT"]],
    ]


def cursos_iniciales():
    """Devuelve los cursos del periodo 2026-2."""
    return [
        ["C01", "2016377", "mrodriguez", "2026-2", "Aula 101",
         ["Lunes 07:00-09:00", "Miércoles 07:00-09:00"],
         "Grupo 1. Clases teóricas y talleres semanales.", ["sramirez", "dtorres"]],
        ["C02", "2026573", "jcastillo", "2026-2", "Sala de cómputo 1",
         ["Martes 09:00-11:00", "Jueves 09:00-11:00"],
         "Grupo 1. Programación en Python.", ["sramirez", "dtorres"]],
        ["C03", "2016375", "jcastillo", "2026-2", "Sala de cómputo 2",
         ["Lunes 11:00-13:00", "Miércoles 11:00-13:00"],
         "Grupo 1. Proyecto final en equipos.", ["jperez", "vcastro"]],
        ["C04", "2015555", "mrodriguez", "2026-2", "Aula 102",
         ["Martes 07:00-09:00", "Jueves 07:00-09:00"],
         "Grupo 1.", ["dtorres", "jperez", "vcastro", "mgomez"]],
        ["C05", "2016696", "lnieto", "2026-2", "Aula 201",
         ["Martes 14:00-16:00", "Jueves 14:00-16:00"],
         "Grupo 1. Análisis y diseño de algoritmos.", ["lmartinez"]],
        ["C06", "2016698", "lnieto", "2026-2", "Laboratorio de hardware",
         ["Viernes 09:00-12:00"],
         "Grupo 1. Incluye prácticas de laboratorio.", ["lmartinez", "nvargas"]],
        ["C07", "2015178", "aherrera", "2026-2", "Aula 203",
         ["Lunes 14:00-16:00", "Miércoles 14:00-16:00"],
         "Grupo 1.", ["mgomez"]],
        ["C08", "2015181", "aherrera", "2026-2", "Aula 104",
         ["Martes 11:00-13:00", "Jueves 11:00-13:00"],
         "Grupo 1.", ["jperez", "vcastro"]],
    ]


def calificaciones_iniciales():
    """Devuelve notas de prueba del periodo actual."""
    return [
        ["C01", "sramirez", "Parcial 1", 4.0],
        ["C01", "sramirez", "Taller 1", 4.5],
        ["C01", "dtorres", "Parcial 1", 2.5],
        ["C01", "dtorres", "Taller 1", 3.0],
        ["C02", "sramirez", "Parcial 1", 4.8],
        ["C02", "dtorres", "Parcial 1", 3.2],
        ["C03", "jperez", "Parcial 1", 3.5],
        ["C03", "jperez", "Proyecto 1", 4.0],
        ["C03", "vcastro", "Parcial 1", 4.6],
        ["C03", "vcastro", "Proyecto 1", 4.2],
        ["C04", "dtorres", "Parcial 1", 2.8],
        ["C04", "jperez", "Parcial 1", 3.0],
        ["C04", "vcastro", "Parcial 1", 4.1],
        ["C04", "mgomez", "Parcial 1", 3.4],
        ["C05", "lmartinez", "Parcial 1", 4.2],
        ["C05", "lmartinez", "Taller 1", 3.8],
        ["C06", "lmartinez", "Laboratorio 1", 4.5],
        ["C06", "nvargas", "Laboratorio 1", 3.9],
        ["C07", "mgomez", "Parcial 1", 3.1],
        ["C08", "jperez", "Parcial 1", 3.3],
    ]


def fallas_iniciales():
    """Devuelve fallas de prueba del periodo actual."""
    return [
        ["C01", "dtorres", "2026-09-07"],
        ["C01", "dtorres", "2026-09-16"],
        ["C02", "dtorres", "2026-09-08"],
        ["C03", "jperez", "2026-09-21"],
        ["C04", "mgomez", "2026-10-01"],
        ["C05", "lmartinez", "2026-09-10"],
        ["C06", "nvargas", "2026-10-02"],
    ]


def historial_inicial():
    """Devuelve las notas finales de periodos anteriores."""
    return [
        # Natalia Vargas: quinto semestre, buen rendimiento.
        ["nvargas", "2016377", "2024-2", 4.6],
        ["nvargas", "2015168", "2024-2", 4.2],
        ["nvargas", "2026573", "2024-2", 4.9],
        ["nvargas", "2015556", "2025-1", 4.0],
        ["nvargas", "2015555", "2025-1", 4.4],
        ["nvargas", "2016375", "2025-1", 4.7],
        ["nvargas", "2015181", "2025-1", 3.8],
        ["nvargas", "2015178", "2025-2", 3.9],
        ["nvargas", "2016699", "2025-2", 4.5],
        ["nvargas", "2016696", "2026-1", 4.2],
        # Laura Martínez: reprobó Sistemas numéricos y la aprobó después.
        ["lmartinez", "2016377", "2025-1", 4.3],
        ["lmartinez", "2015168", "2025-1", 4.0],
        ["lmartinez", "2026573", "2025-1", 4.7],
        ["lmartinez", "2015556", "2025-2", 3.9],
        ["lmartinez", "2015555", "2025-2", 3.6],
        ["lmartinez", "2016375", "2025-2", 4.5],
        ["lmartinez", "2015181", "2025-2", 2.8],
        ["lmartinez", "2016699", "2026-1", 4.4],
        ["lmartinez", "2015181", "2026-1", 3.3],
        ["lmartinez", "2015178", "2026-1", 4.1],
        # Mateo Gómez: reprobó Álgebra lineal básica y la está repitiendo.
        ["mgomez", "2016377", "2025-2", 3.4],
        ["mgomez", "2026573", "2025-2", 3.9],
        ["mgomez", "2015168", "2025-2", 3.1],
        ["mgomez", "2015556", "2026-1", 3.2],
        ["mgomez", "2016375", "2026-1", 3.6],
        ["mgomez", "2015555", "2026-1", 2.9],
        ["mgomez", "2015181", "2026-1", 3.5],
        # Juan Pérez: reprobó Cálculo diferencial y no la está repitiendo.
        ["jperez", "2016377", "2026-1", 2.6],
        ["jperez", "2015168", "2026-1", 3.5],
        ["jperez", "2026573", "2026-1", 4.0],
        # Valentina Castro: aprobó todo.
        ["vcastro", "2016377", "2026-1", 4.2],
        ["vcastro", "2015168", "2026-1", 3.8],
        ["vcastro", "2026573", "2026-1", 4.5],
        # Sofía Ramírez y Daniel Torres están en primer semestre: sin historial.
    ]


def obtener_datos_iniciales():
    """Devuelve la lista 'datos' con las 6 tablas, en el orden de config.py."""
    return [
        usuarios_iniciales(),
        asignaturas_iniciales(),
        cursos_iniciales(),
        calificaciones_iniciales(),
        fallas_iniciales(),
        historial_inicial(),
    ]
