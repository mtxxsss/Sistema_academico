"""Lógica del sistema: búsquedas, promedios, registros, validaciones y recomendador.

Aquí no se usa input() ni print(); de la pantalla se encarga main.py.
'datos' es la lista con las 6 tablas (las posiciones están en config.py).
"""

import config


# ---------------------------------------------------------------------------
# Búsquedas
# ---------------------------------------------------------------------------

def buscar_usuario(datos, usuario):
    """Devuelve el registro del usuario, o None si no existe."""
    for registro in datos[config.TABLA_USUARIOS]:
        if registro[config.USUARIO_USUARIO] == usuario:
            return registro
    return None


def buscar_asignatura(datos, codigo):
    """Devuelve la asignatura con ese código, o None si no existe."""
    for asignatura in datos[config.TABLA_ASIGNATURAS]:
        if asignatura[config.ASIGNATURA_CODIGO] == codigo:
            return asignatura
    return None


def nombre_de_usuario(datos, usuario):
    """Devuelve el nombre completo de un usuario."""
    registro = buscar_usuario(datos, usuario)
    if registro is None:
        return usuario
    return registro[config.USUARIO_NOMBRE]


def nombre_de_asignatura(datos, codigo):
    """Devuelve el nombre de una asignatura."""
    asignatura = buscar_asignatura(datos, codigo)
    if asignatura is None:
        return codigo
    return asignatura[config.ASIGNATURA_NOMBRE]


def nombre_enfoque(codigo_enfoque):
    """Devuelve el nombre de un enfoque a partir de su código (ej.: 'IA')."""
    for codigo, nombre in config.ENFOQUES:
        if codigo == codigo_enfoque:
            return nombre
    return codigo_enfoque


def descripcion_curso(datos, curso):
    """Devuelve un texto como 'C04 - Álgebra lineal básica'."""
    nombre = nombre_de_asignatura(datos, curso[config.CURSO_ASIGNATURA])
    return curso[config.CURSO_CODIGO] + " - " + nombre


# ---------------------------------------------------------------------------
# Cursos
# ---------------------------------------------------------------------------

def cursos_del_docente(datos, usuario):
    """Devuelve los cursos que dicta el docente."""
    cursos = []
    for curso in datos[config.TABLA_CURSOS]:
        if curso[config.CURSO_DOCENTE] == usuario:
            cursos.append(curso)
    return cursos


def cursos_del_estudiante(datos, usuario):
    """Devuelve los cursos en los que está matriculado el estudiante."""
    cursos = []
    for curso in datos[config.TABLA_CURSOS]:
        if usuario in curso[config.CURSO_ESTUDIANTES]:
            cursos.append(curso)
    return cursos


def estudiantes_del_curso(datos, curso):
    """Devuelve los registros de usuario de los estudiantes del curso."""
    estudiantes = []
    for usuario in curso[config.CURSO_ESTUDIANTES]:
        registro = buscar_usuario(datos, usuario)
        if registro is not None:
            estudiantes.append(registro)
    return estudiantes


# ---------------------------------------------------------------------------
# Notas y promedios
# ---------------------------------------------------------------------------

def es_aprobada(nota):
    """Indica si la nota (redondeada a 2 decimales) es 3.0 o más."""
    return round(nota, 2) >= config.NOTA_APROBATORIA


def promedio(valores):
    """Promedio simple de una lista de números, o None si está vacía."""
    if len(valores) == 0:
        return None
    return sum(valores) / len(valores)


def notas_del_estudiante(datos, curso, usuario):
    """Devuelve las calificaciones del estudiante en el curso."""
    notas = []
    for calificacion in datos[config.TABLA_CALIFICACIONES]:
        if (calificacion[config.CALIFICACION_CURSO] == curso[config.CURSO_CODIGO]
                and calificacion[config.CALIFICACION_ESTUDIANTE] == usuario):
            notas.append(calificacion)
    return notas


def buscar_calificacion(datos, curso, usuario, descripcion):
    """Busca la nota de una evaluación (sin importar mayúsculas). Devuelve None si no hay."""
    for calificacion in notas_del_estudiante(datos, curso, usuario):
        if calificacion[config.CALIFICACION_DESCRIPCION].lower() == descripcion.lower():
            return calificacion
    return None


def promedio_en_curso(datos, curso, usuario):
    """Promedio del estudiante en el curso, o None si no tiene notas."""
    valores = []
    for calificacion in notas_del_estudiante(datos, curso, usuario):
        valores.append(calificacion[config.CALIFICACION_NOTA])
    return promedio(valores)


def promedio_del_curso(datos, curso):
    """Promedio de los promedios de los estudiantes que ya tienen notas."""
    promedios = []
    for usuario in curso[config.CURSO_ESTUDIANTES]:
        valor = promedio_en_curso(datos, curso, usuario)
        if valor is not None:
            promedios.append(valor)
    return promedio(promedios)


def promedio_periodo(datos, usuario):
    """Promedio de los promedios del estudiante en sus cursos actuales."""
    promedios = []
    for curso in cursos_del_estudiante(datos, usuario):
        valor = promedio_en_curso(datos, curso, usuario)
        if valor is not None:
            promedios.append(valor)
    return promedio(promedios)


# ---------------------------------------------------------------------------
# Fallas
# ---------------------------------------------------------------------------

def fallas_del_estudiante(datos, curso, usuario):
    """Devuelve las fechas de las fallas del estudiante en el curso, ordenadas."""
    fechas = []
    for falla in datos[config.TABLA_FALLAS]:
        if (falla[config.FALLA_CURSO] == curso[config.CURSO_CODIGO]
                and falla[config.FALLA_ESTUDIANTE] == usuario):
            fechas.append(falla[config.FALLA_FECHA])
    fechas.sort()
    return fechas


def existe_falla(datos, curso, usuario, fecha):
    """Indica si el estudiante ya tiene falla en esa fecha."""
    return fecha in fallas_del_estudiante(datos, curso, usuario)


# ---------------------------------------------------------------------------
# Horarios
# ---------------------------------------------------------------------------

def horario_semanal(datos, cursos):
    """Devuelve tuplas (numero_dia, horas, dia, curso, aula) ordenadas por día y hora."""
    clases = []
    for curso in cursos:
        for sesion in curso[config.CURSO_HORARIO]:
            dia, horas = sesion.split(" ")   # "Lunes 07:00-09:00"
            numero_dia = config.DIAS_SEMANA.index(dia)
            clases.append((numero_dia, horas, dia, descripcion_curso(datos, curso),
                           curso[config.CURSO_AULA]))
    clases.sort()   # las tuplas se ordenan por el primer valor, luego el segundo...
    return clases


# ---------------------------------------------------------------------------
# Historial y plan de estudios
# ---------------------------------------------------------------------------

def historial_del_estudiante(datos, usuario):
    """Devuelve los registros del historial del estudiante."""
    registros = []
    for registro in datos[config.TABLA_HISTORIAL]:
        if registro[config.HISTORIAL_ESTUDIANTE] == usuario:
            registros.append(registro)
    return registros


def asignaturas_aprobadas(datos, usuario):
    """Devuelve los códigos de las asignaturas aprobadas."""
    aprobadas = []
    for registro in historial_del_estudiante(datos, usuario):
        codigo = registro[config.HISTORIAL_ASIGNATURA]
        if es_aprobada(registro[config.HISTORIAL_NOTA]) and codigo not in aprobadas:
            aprobadas.append(codigo)
    return aprobadas


def asignaturas_reprobadas(datos, usuario):
    """Devuelve los códigos de las asignaturas reprobadas que aún no aprueba."""
    aprobadas = asignaturas_aprobadas(datos, usuario)
    reprobadas = []
    for registro in historial_del_estudiante(datos, usuario):
        codigo = registro[config.HISTORIAL_ASIGNATURA]
        if codigo not in aprobadas and codigo not in reprobadas:
            reprobadas.append(codigo)
    return reprobadas


def asignaturas_en_curso(datos, usuario):
    """Devuelve los códigos de las asignaturas que cursa este periodo."""
    codigos = []
    for curso in cursos_del_estudiante(datos, usuario):
        codigos.append(curso[config.CURSO_ASIGNATURA])
    return codigos


def creditos_aprobados(datos, usuario):
    """Suma los créditos aprobados (cada asignatura cuenta una vez)."""
    total = 0
    for codigo in asignaturas_aprobadas(datos, usuario):
        asignatura = buscar_asignatura(datos, codigo)
        if asignatura is not None:
            total = total + asignatura[config.ASIGNATURA_CREDITOS]
    return total


def promedio_acumulado(datos, usuario):
    """Promedio del historial ponderado por créditos (incluye reprobadas), o None."""
    suma_notas = 0
    suma_creditos = 0
    for registro in historial_del_estudiante(datos, usuario):
        asignatura = buscar_asignatura(datos, registro[config.HISTORIAL_ASIGNATURA])
        if asignatura is not None:
            creditos = asignatura[config.ASIGNATURA_CREDITOS]
            suma_notas = suma_notas + registro[config.HISTORIAL_NOTA] * creditos
            suma_creditos = suma_creditos + creditos
    if suma_creditos == 0:
        return None
    return suma_notas / suma_creditos


def prerrequisitos_faltantes(asignatura, aprobadas):
    """Devuelve los prerrequisitos que el estudiante aún no aprueba."""
    faltantes = []
    for codigo in asignatura[config.ASIGNATURA_PRERREQUISITOS]:
        if codigo not in aprobadas:
            faltantes.append(codigo)
    return faltantes


def estado_asignatura(asignatura, aprobadas, reprobadas, en_curso):
    """Devuelve APROBADA, CURSANDO, REPROBADA, BLOQUEADA o DISPONIBLE."""
    codigo = asignatura[config.ASIGNATURA_CODIGO]
    if codigo in aprobadas:
        return "APROBADA"
    if codigo in en_curso:
        return "CURSANDO"
    if codigo in reprobadas:
        return "REPROBADA"
    if len(prerrequisitos_faltantes(asignatura, aprobadas)) > 0:
        return "BLOQUEADA"
    return "DISPONIBLE"


def ordenar_por_semestre(asignaturas):
    """Devuelve una lista nueva ordenada por semestre y código."""
    tuplas = []
    for i in range(len(asignaturas)):
        semestre = asignaturas[i][config.ASIGNATURA_SEMESTRE]
        codigo = asignaturas[i][config.ASIGNATURA_CODIGO]
        tuplas.append((semestre, codigo, i))
    tuplas.sort()
    ordenadas = []
    for semestre, codigo, i in tuplas:
        ordenadas.append(asignaturas[i])
    return ordenadas


# ---------------------------------------------------------------------------
# Cambios del docente: validan, cambian 'datos' y devuelven (exito, mensaje)
# ---------------------------------------------------------------------------

def registrar_calificacion(datos, curso, docente, estudiante, descripcion, nota):
    """Agrega la nota de un estudiante en una evaluación."""
    if curso[config.CURSO_DOCENTE] != docente:
        return (False, "Solo puede registrar notas en sus propios cursos.")
    if estudiante not in curso[config.CURSO_ESTUDIANTES]:
        return (False, "El estudiante no está matriculado en este curso.")
    if nota < config.NOTA_MINIMA or nota > config.NOTA_MAXIMA:
        return (False, "La nota debe estar entre 0.0 y 5.0.")
    if buscar_calificacion(datos, curso, estudiante, descripcion) is not None:
        return (False, "Ya tiene nota en '" + descripcion + "'. Use la opción Modificar.")
    nueva = [curso[config.CURSO_CODIGO], estudiante, descripcion, nota]
    datos[config.TABLA_CALIFICACIONES].append(nueva)
    return (True, "Calificación registrada.")


def modificar_calificacion(curso, docente, calificacion, nueva_nota):
    """Cambia el valor de una calificación existente."""
    if curso[config.CURSO_DOCENTE] != docente:
        return (False, "Solo puede modificar notas de sus propios cursos.")
    if calificacion[config.CALIFICACION_CURSO] != curso[config.CURSO_CODIGO]:
        return (False, "Esa calificación no pertenece a este curso.")
    if nueva_nota < config.NOTA_MINIMA or nueva_nota > config.NOTA_MAXIMA:
        return (False, "La nota debe estar entre 0.0 y 5.0.")
    # 'calificacion' es la misma lista que está en 'datos', así que el cambio queda allá.
    calificacion[config.CALIFICACION_NOTA] = nueva_nota
    return (True, "Calificación modificada.")


def registrar_falla(datos, curso, docente, estudiante, fecha):
    """Agrega una falla del estudiante en la fecha indicada."""
    if curso[config.CURSO_DOCENTE] != docente:
        return (False, "Solo puede registrar fallas en sus propios cursos.")
    if estudiante not in curso[config.CURSO_ESTUDIANTES]:
        return (False, "El estudiante no está matriculado en este curso.")
    if existe_falla(datos, curso, estudiante, fecha):
        return (False, "Ya tiene una falla registrada en esa fecha.")
    datos[config.TABLA_FALLAS].append([curso[config.CURSO_CODIGO], estudiante, fecha])
    return (True, "Falla registrada.")


def modificar_informacion_curso(curso, docente, aula, descripcion):
    """Cambia el aula y la descripción del curso."""
    if curso[config.CURSO_DOCENTE] != docente:
        return (False, "Solo puede modificar la información de sus propios cursos.")
    if not texto_valido(aula) or not texto_valido(descripcion):
        return (False, "El aula y la descripción deben tener de 1 a 60 caracteres, sin '|'.")
    curso[config.CURSO_AULA] = aula.strip()
    curso[config.CURSO_DESCRIPCION] = descripcion.strip()
    return (True, "Información del curso actualizada.")


# ---------------------------------------------------------------------------
# Validación de lo que escribe el usuario: devuelven el valor o None
# ---------------------------------------------------------------------------

def convertir_opcion(texto, minimo, maximo):
    """Convierte el texto en un entero entre minimo y maximo."""
    texto = texto.strip()
    if not texto.isdigit():
        return None
    numero = int(texto)
    if numero < minimo or numero > maximo:
        return None
    return numero


def convertir_nota(texto):
    """Convierte '4.5' o '4,5' en una nota de 0.0 a 5.0 con máximo un decimal."""
    texto = texto.strip().replace(",", ".")
    partes = texto.split(".")
    if len(partes) > 2 or not partes[0].isdigit():
        return None
    if len(partes) == 2 and (len(partes[1]) != 1 or not partes[1].isdigit()):
        return None
    nota = float(texto)
    if nota < config.NOTA_MINIMA or nota > config.NOTA_MAXIMA:
        return None
    return nota


def es_bisiesto(anio):
    """Indica si el año es bisiesto."""
    return (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0


def dias_del_mes(anio, mes):
    """Devuelve cuántos días tiene el mes."""
    if mes == 2:
        if es_bisiesto(anio):
            return 29
        return 28
    if mes == 4 or mes == 6 or mes == 9 or mes == 11:
        return 30
    return 31


def convertir_fecha(texto):
    """Revisa que el texto sea una fecha AAAA-MM-DD que exista. Devuelve el texto o None."""
    texto = texto.strip()
    partes = texto.split("-")
    if len(partes) != 3 or len(partes[0]) != 4 or len(partes[1]) != 2 or len(partes[2]) != 2:
        return None
    if not (partes[0].isdigit() and partes[1].isdigit() and partes[2].isdigit()):
        return None
    anio = int(partes[0])
    mes = int(partes[1])
    dia = int(partes[2])
    if mes < 1 or mes > 12 or dia < 1 or dia > dias_del_mes(anio, mes):
        return None
    return texto


def texto_valido(texto):
    """Indica si el texto tiene de 1 a 60 caracteres y no tiene '|' (separa campos)."""
    texto = texto.strip()
    return len(texto) > 0 and len(texto) <= config.LARGO_MAXIMO_TEXTO and "|" not in texto


# ---------------------------------------------------------------------------
# Recomendador
# ---------------------------------------------------------------------------

def asignaturas_candidatas(datos, usuario):
    """Asignaturas no aprobadas, no en curso y con los prerrequisitos aprobados."""
    aprobadas = asignaturas_aprobadas(datos, usuario)
    en_curso = asignaturas_en_curso(datos, usuario)
    candidatas = []
    for asignatura in datos[config.TABLA_ASIGNATURAS]:
        codigo = asignatura[config.ASIGNATURA_CODIGO]
        if codigo not in aprobadas and codigo not in en_curso:
            if len(prerrequisitos_faltantes(asignatura, aprobadas)) == 0:
                candidatas.append(asignatura)
    return candidatas


def razones_de_recomendacion(datos, asignatura, enfoque, reprobadas):
    """Devuelve las frases que explican por qué se recomienda la asignatura."""
    prerrequisitos = asignatura[config.ASIGNATURA_PRERREQUISITOS]
    razones = []
    if enfoque in asignatura[config.ASIGNATURA_ENFOQUES]:
        razones.append("Está relacionada con tu enfoque: " + nombre_enfoque(enfoque) + ".")
    else:
        razones.append("No es de tu enfoque, pero puedes cursarla y completa tu carga.")
    if len(prerrequisitos) == 0:
        razones.append("No tiene prerrequisitos.")
    else:
        nombres = []
        for codigo in prerrequisitos:
            nombres.append(nombre_de_asignatura(datos, codigo))
        razones.append("Ya aprobaste sus prerrequisitos: " + ", ".join(nombres) + ".")
    if not asignatura[config.ASIGNATURA_VERIFICADOS]:
        razones.append("Sus prerrequisitos son de simulación (pendiente de verificación).")
    if asignatura[config.ASIGNATURA_CODIGO] in reprobadas:
        razones.append("La reprobaste antes; conviene repetirla.")
    razones.append("La malla curricular la sugiere para el semestre "
                   + str(asignatura[config.ASIGNATURA_SEMESTRE]) + ".")
    return razones


def recomendar_asignaturas(datos, usuario, enfoque, limite_creditos):
    """Devuelve (recomendadas, no_caben, creditos_usados) sin pasar el límite.

    Cada recomendada es una tupla (asignatura, razones).
    """
    # 1. Primero las del enfoque y después las demás, cada grupo por semestre.
    del_enfoque = []
    otras = []
    for asignatura in asignaturas_candidatas(datos, usuario):
        if enfoque in asignatura[config.ASIGNATURA_ENFOQUES]:
            del_enfoque.append(asignatura)
        else:
            otras.append(asignatura)
    ordenadas = ordenar_por_semestre(del_enfoque) + ordenar_por_semestre(otras)
    # 2. Se agregan en ese orden mientras quepan en el límite de créditos.
    reprobadas = asignaturas_reprobadas(datos, usuario)
    recomendadas = []
    no_caben = []
    creditos_usados = 0
    for asignatura in ordenadas:
        creditos = asignatura[config.ASIGNATURA_CREDITOS]
        if creditos_usados + creditos <= limite_creditos:
            razones = razones_de_recomendacion(datos, asignatura, enfoque, reprobadas)
            recomendadas.append((asignatura, razones))
            creditos_usados = creditos_usados + creditos
        else:
            no_caben.append(asignatura)
    return (recomendadas, no_caben, creditos_usados)
