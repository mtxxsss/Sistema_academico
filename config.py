"""Constantes del sistema. Ningún módulo las modifica."""


# Archivo de datos (se crea en la carpeta desde donde se ejecuta el programa).
ARCHIVO_DATOS = "datos_cifrados.txt"

NOMBRE_SISTEMA = "SISTEMA DE GESTIÓN ACADÉMICA"
NOMBRE_UNIVERSIDAD = "Universidad Ficticia de Bogotá"
NOMBRE_PROGRAMA = "Ciencias de la Computación (basado en el plan de la UNAL, sede Bogotá)"
PERIODO_ACTUAL = "2026-2"

NOTA_MINIMA = 0.0
NOTA_MAXIMA = 5.0
NOTA_APROBATORIA = 3.0

DIAS_SEMANA = ("Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado")
PALABRA_SALIR = "salir"
LARGO_MAXIMO_TEXTO = 60


# ---------------------------------------------------------------------------
# Cifrado César (solo educativo: no protege los datos de verdad)
# ---------------------------------------------------------------------------

ALFABETO_CESAR = ("abcdefghijklmnñopqrstuvwxyz"
                  + "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
                  + "0123456789"
                  + "áéíóúüÁÉÍÓÚÜ")
DESPLAZAMIENTO_CESAR = 7


# ---------------------------------------------------------------------------
# Posiciones de los datos
# ---------------------------------------------------------------------------
# 'datos' es una lista con 6 tablas, y cada tabla es una lista de registros.
# Cada registro también es una lista. Estas constantes dicen en qué posición
# está cada cosa, para escribir curso[CURSO_AULA] en vez de curso[4].

# Tablas dentro de 'datos'.
TABLA_USUARIOS = 0
TABLA_ASIGNATURAS = 1
TABLA_CURSOS = 2
TABLA_CALIFICACIONES = 3
TABLA_FALLAS = 4
TABLA_HISTORIAL = 5

# Usuario: [usuario, nombre, rol]
USUARIO_USUARIO = 0
USUARIO_NOMBRE = 1
USUARIO_ROL = 2

# Asignatura: [codigo, nombre, creditos, semestre, tipo, prerrequisitos, verificados, enfoques]
ASIGNATURA_CODIGO = 0
ASIGNATURA_NOMBRE = 1
ASIGNATURA_CREDITOS = 2
ASIGNATURA_SEMESTRE = 3
ASIGNATURA_TIPO = 4
ASIGNATURA_PRERREQUISITOS = 5   # lista de códigos
ASIGNATURA_VERIFICADOS = 6      # True si los prerrequisitos son los oficiales
ASIGNATURA_ENFOQUES = 7         # lista de códigos de enfoque

# Curso: [codigo, asignatura, docente, periodo, aula, horario, descripcion, estudiantes]
CURSO_CODIGO = 0
CURSO_ASIGNATURA = 1
CURSO_DOCENTE = 2
CURSO_PERIODO = 3
CURSO_AULA = 4
CURSO_HORARIO = 5       # lista de textos como "Lunes 07:00-09:00"
CURSO_DESCRIPCION = 6
CURSO_ESTUDIANTES = 7   # lista de usuarios

# Calificación: [curso, estudiante, descripcion, nota]
CALIFICACION_CURSO = 0
CALIFICACION_ESTUDIANTE = 1
CALIFICACION_DESCRIPCION = 2
CALIFICACION_NOTA = 3

# Falla: [curso, estudiante, fecha]
FALLA_CURSO = 0
FALLA_ESTUDIANTE = 1
FALLA_FECHA = 2

# Historial: [estudiante, asignatura, periodo, nota]
HISTORIAL_ESTUDIANTE = 0
HISTORIAL_ASIGNATURA = 1
HISTORIAL_PERIODO = 2
HISTORIAL_NOTA = 3


# ---------------------------------------------------------------------------
# Recomendador
# ---------------------------------------------------------------------------

# Enfoques: (código, nombre).
ENFOQUES = (
    ("IA", "Inteligencia artificial"),
    ("SEG", "Ciberseguridad"),
    ("MAT", "Matemáticas y topología"),
    ("DAT", "Ciencia de datos"),
    ("SW", "Desarrollo de software"),
    ("CIEN", "Computación científica"),
    ("SIS", "Sistemas y redes"),
)

# Cargas: (nombre, máximo de créditos). Valores de simulación, no oficiales.
CARGAS_ACADEMICAS = (
    ("Baja", 10),
    ("Moderada", 15),
    ("Alta", 20),
)
