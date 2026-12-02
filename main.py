"""Sistema de Gestión Académica: todo lo que se ve en pantalla.

Ejecutar desde la carpeta del proyecto con:  python3 main.py
Los cálculos están en funciones.py y el guardado en almacenamiento.py.
"""

import almacenamiento
import config
import funciones


ANCHO = 66   # ancho de las líneas de los títulos


# ---------------------------------------------------------------------------
# Pantalla y entradas
# ---------------------------------------------------------------------------

def mostrar_titulo(texto):
    """Muestra un título entre dos líneas."""
    print()
    print("=" * ANCHO)
    print("  " + texto)
    print("=" * ANCHO)


def mostrar_subtitulo(texto):
    """Muestra un subtítulo subrayado."""
    print()
    print(texto)
    print("-" * len(texto))


def pausar():
    """Espera a que el usuario presione Enter."""
    input("\nPresione Enter para volver al menú...")


def formatear_nota(nota):
    """Nota con un decimal, ej.: '4.5'."""
    return f"{nota:.1f}"


def formatear_promedio(valor):
    """Promedio con dos decimales, o '-' si no hay."""
    if valor is None:
        return "-"
    return f"{valor:.2f}"


def texto_calificacion(calificacion):
    """Texto como 'Parcial 1: 4.5'."""
    descripcion = calificacion[config.CALIFICACION_DESCRIPCION]
    return descripcion + ": " + formatear_nota(calificacion[config.CALIFICACION_NOTA])


def texto_asignatura(asignatura):
    """Texto como '2015168 Fundamentos de matemáticas (4 créditos)'."""
    return (asignatura[config.ASIGNATURA_CODIGO] + " " + asignatura[config.ASIGNATURA_NOMBRE]
            + f" ({asignatura[config.ASIGNATURA_CREDITOS]} créditos)")


def leer_opcion(mensaje, minimo, maximo):
    """Pide un número entre minimo y maximo hasta que sea válido."""
    while True:
        opcion = funciones.convertir_opcion(input(mensaje), minimo, maximo)
        if opcion is not None:
            return opcion
        print(f"Opción no válida. Escriba un número entre {minimo} y {maximo}.")


def leer_texto(mensaje, permitir_vacio):
    """Pide un texto válido. Si permitir_vacio es True, Enter devuelve ""."""
    while True:
        texto = input(mensaje).strip()
        if texto == "" and permitir_vacio:
            return ""
        if funciones.texto_valido(texto):
            return texto
        print(f"Escriba un texto de 1 a {config.LARGO_MAXIMO_TEXTO} caracteres, sin '|'.")


def leer_nota(mensaje):
    """Pide una nota de 0.0 a 5.0. Devuelve None si el usuario deja vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto == "":
            return None
        nota = funciones.convertir_nota(texto)
        if nota is not None:
            return nota
        print("    Nota no válida. Escriba un número de 0.0 a 5.0 con un decimal (ej.: 4.5).")


def leer_fecha(mensaje):
    """Pide una fecha AAAA-MM-DD hasta que sea válida."""
    while True:
        fecha = funciones.convertir_fecha(input(mensaje))
        if fecha is not None:
            return fecha
        print("Fecha no válida. Use el formato AAAA-MM-DD (ej.: 2026-11-30).")


def leer_si_no(mensaje):
    """Pide s o n. Devuelve True para s y False para n."""
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta == "s":
            return True
        if respuesta == "n":
            return False
        print("Responda s (sí) o n (no).")


def elegir_de_lista(titulo, opciones):
    """Muestra opciones numeradas. Devuelve la posición elegida, o None si elige 0."""
    mostrar_subtitulo(titulo)
    for i in range(len(opciones)):
        print(f"  {i + 1}. {opciones[i]}")
    print("  0. Volver")
    opcion = leer_opcion("Seleccione una opción: ", 0, len(opciones))
    if opcion == 0:
        return None
    return opcion - 1


def mostrar_menu(titulo, encabezado, opciones):
    """Muestra un menú y devuelve el número elegido."""
    mostrar_titulo(titulo)
    if encabezado != "":
        print("  " + encabezado)
        print()
    for i in range(len(opciones)):
        print(f"  {i + 1:2d}. {opciones[i]}")
    return leer_opcion("\nSeleccione una opción: ", 1, len(opciones))


def guardar(datos):
    """Guarda los datos en el archivo."""
    almacenamiento.guardar_datos(datos, config.ARCHIVO_DATOS)


def mostrar_horario(titulo, clases):
    """Muestra las clases agrupadas por día."""
    mostrar_titulo(titulo)
    if len(clases) == 0:
        print("No hay clases registradas.")
    dia_anterior = ""
    for numero_dia, horas, dia, descripcion, aula in clases:
        if dia != dia_anterior:
            print("\n  " + dia)
            dia_anterior = dia
        print(f"    {horas}  {descripcion}  ({aula})")
    pausar()


# ---------------------------------------------------------------------------
# Menú del docente
# ---------------------------------------------------------------------------

OPCIONES_DOCENTE = (
    "Consultar mis cursos",
    "Seleccionar un curso",
    "Consultar estudiantes matriculados",
    "Registrar calificaciones",
    "Modificar calificaciones",
    "Consultar notas",
    "Registrar fallas",
    "Consultar fallas",
    "Consultar horarios",
    "Modificar información básica del curso",
    "Cerrar sesión",
)


def menu_docente(datos, docente):
    """Muestra el menú del docente hasta que cierre sesión."""
    usuario = docente[config.USUARIO_USUARIO]
    curso = None   # curso elegido con la opción 2
    while True:
        if curso is None:
            encabezado = "Curso seleccionado: ninguno"
        else:
            encabezado = "Curso seleccionado: " + funciones.descripcion_curso(datos, curso)
        titulo = "MENÚ DOCENTE - " + docente[config.USUARIO_NOMBRE]
        opcion = mostrar_menu(titulo, encabezado, OPCIONES_DOCENTE)
        if opcion == 11:
            return
        if opcion == 1:
            mostrar_cursos_docente(datos, usuario)
        elif opcion == 2:
            curso = seleccionar_curso(datos, usuario, curso)
        elif opcion == 9:
            cursos = funciones.cursos_del_docente(datos, usuario)
            mostrar_horario("MI HORARIO SEMANAL", funciones.horario_semanal(datos, cursos))
        else:
            # Las demás opciones necesitan un curso seleccionado.
            if curso is None:
                print("\nPara esta opción primero debe seleccionar un curso.")
                curso = seleccionar_curso(datos, usuario, curso)
            if curso is not None:
                ejecutar_opcion_de_curso(datos, usuario, curso, opcion)


def ejecutar_opcion_de_curso(datos, usuario, curso, opcion):
    """Ejecuta una opción del docente sobre el curso seleccionado."""
    if opcion == 3:
        mostrar_estudiantes_curso(datos, curso)
    elif opcion == 4:
        registrar_calificaciones(datos, usuario, curso)
    elif opcion == 5:
        modificar_calificaciones(datos, usuario, curso)
    elif opcion == 6:
        mostrar_notas_curso(datos, curso)
    elif opcion == 7:
        registrar_fallas(datos, usuario, curso)
    elif opcion == 8:
        mostrar_fallas_curso(datos, curso)
    elif opcion == 10:
        modificar_informacion_curso(datos, usuario, curso)


def seleccionar_curso(datos, usuario, curso_actual):
    """Deja elegir un curso del docente. Si vuelve, se queda el que estaba."""
    cursos = funciones.cursos_del_docente(datos, usuario)
    if len(cursos) == 0:
        print("No tiene cursos asignados.")
        return curso_actual
    textos = []
    for curso in cursos:
        periodo = curso[config.CURSO_PERIODO]
        textos.append(funciones.descripcion_curso(datos, curso) + " (" + periodo + ")")
    posicion = elegir_de_lista("Seleccione un curso", textos)
    if posicion is None:
        return curso_actual
    return cursos[posicion]


def mostrar_informacion_curso(datos, curso):
    """Muestra la información básica de un curso."""
    asignatura = funciones.buscar_asignatura(datos, curso[config.CURSO_ASIGNATURA])
    docente = funciones.nombre_de_usuario(datos, curso[config.CURSO_DOCENTE])
    mostrar_subtitulo(funciones.descripcion_curso(datos, curso))
    print("  Código de la asignatura: " + asignatura[config.ASIGNATURA_CODIGO])
    print(f"  Créditos: {asignatura[config.ASIGNATURA_CREDITOS]}")
    print("  Periodo: " + curso[config.CURSO_PERIODO])
    print("  Docente: " + docente)
    print("  Aula: " + curso[config.CURSO_AULA])
    print("  Horario: " + ", ".join(curso[config.CURSO_HORARIO]))
    print("  Descripción: " + curso[config.CURSO_DESCRIPCION])
    print(f"  Estudiantes matriculados: {len(curso[config.CURSO_ESTUDIANTES])}")


def mostrar_cursos_docente(datos, usuario):
    """Muestra los cursos que dicta el docente."""
    mostrar_titulo("MIS CURSOS")
    cursos = funciones.cursos_del_docente(datos, usuario)
    if len(cursos) == 0:
        print("No tiene cursos asignados.")
    for curso in cursos:
        mostrar_informacion_curso(datos, curso)
    pausar()


def mostrar_estudiantes_curso(datos, curso):
    """Muestra los estudiantes matriculados en el curso."""
    mostrar_titulo("ESTUDIANTES - " + funciones.descripcion_curso(datos, curso))
    estudiantes = funciones.estudiantes_del_curso(datos, curso)
    if len(estudiantes) == 0:
        print("No hay estudiantes matriculados.")
    numero = 0
    for usuario, nombre, rol in estudiantes:
        numero = numero + 1
        print(f"  {numero}. {nombre} (usuario: {usuario})")
    print(f"\nTotal: {len(estudiantes)} estudiantes")
    pausar()


def registrar_calificaciones(datos, docente, curso):
    """Pide la nota de una evaluación para cada estudiante del curso."""
    mostrar_titulo("REGISTRAR CALIFICACIONES - " + funciones.descripcion_curso(datos, curso))
    estudiantes = funciones.estudiantes_del_curso(datos, curso)
    if len(estudiantes) == 0:
        print("No hay estudiantes matriculados.")
        pausar()
        return
    descripcion = leer_texto("Nombre de la evaluación (ej.: Parcial 2): ", False)
    print("Escriba la nota de cada estudiante (0.0 a 5.0). Deje vacío para omitir.")
    registradas = 0
    for usuario, nombre, rol in estudiantes:
        anterior = funciones.buscar_calificacion(datos, curso, usuario, descripcion)
        if anterior is not None:
            nota_anterior = formatear_nota(anterior[config.CALIFICACION_NOTA])
            print(f"  {nombre}: ya tiene {nota_anterior} (para cambiarla use Modificar).")
        else:
            nota = leer_nota(f"  {nombre}: ")
            if nota is not None:
                exito, mensaje = funciones.registrar_calificacion(
                    datos, curso, docente, usuario, descripcion, nota)
                if exito:
                    guardar(datos)
                    registradas = registradas + 1
                else:
                    print("    " + mensaje)
    print(f"\nCalificaciones registradas y guardadas: {registradas}")
    pausar()


def elegir_estudiante(datos, curso):
    """Deja elegir un estudiante del curso. Devuelve su registro o None."""
    estudiantes = funciones.estudiantes_del_curso(datos, curso)
    if len(estudiantes) == 0:
        print("No hay estudiantes matriculados.")
        return None
    nombres = []
    for estudiante in estudiantes:
        nombres.append(estudiante[config.USUARIO_NOMBRE])
    posicion = elegir_de_lista("Seleccione el estudiante", nombres)
    if posicion is None:
        return None
    return estudiantes[posicion]


def modificar_calificaciones(datos, docente, curso):
    """Cambia una nota ya registrada, con confirmación."""
    mostrar_titulo("MODIFICAR CALIFICACIONES - " + funciones.descripcion_curso(datos, curso))
    estudiante = elegir_estudiante(datos, curso)
    if estudiante is None:
        return
    notas = funciones.notas_del_estudiante(datos, curso, estudiante[config.USUARIO_USUARIO])
    if len(notas) == 0:
        print(estudiante[config.USUARIO_NOMBRE] + " no tiene notas en este curso.")
        pausar()
        return
    textos = []
    for calificacion in notas:
        textos.append(texto_calificacion(calificacion))
    posicion = elegir_de_lista("Seleccione la nota que desea modificar", textos)
    if posicion is None:
        return
    calificacion = notas[posicion]
    nueva_nota = leer_nota("Nueva nota (deje vacío para cancelar): ")
    if nueva_nota is None:
        print("No se hizo ningún cambio.")
        pausar()
        return
    anterior = formatear_nota(calificacion[config.CALIFICACION_NOTA])
    if leer_si_no(f"¿Cambiar {anterior} por {formatear_nota(nueva_nota)}? (s/n): "):
        exito, mensaje = funciones.modificar_calificacion(curso, docente, calificacion, nueva_nota)
        print(mensaje)
        if exito:
            guardar(datos)
    else:
        print("No se hizo ningún cambio.")
    pausar()


def texto_estado(promedio):
    """Devuelve '(aprobando)', '(en riesgo)' o '' si no hay promedio."""
    if promedio is None:
        return ""
    if funciones.es_aprobada(promedio):
        return "(aprobando)"
    return "(en riesgo)"


def mostrar_notas_curso(datos, curso):
    """Muestra las notas y el promedio de cada estudiante y del curso."""
    mostrar_titulo("NOTAS - " + funciones.descripcion_curso(datos, curso))
    for usuario, nombre, rol in funciones.estudiantes_del_curso(datos, curso):
        notas = funciones.notas_del_estudiante(datos, curso, usuario)
        promedio = funciones.promedio_en_curso(datos, curso, usuario)
        print(f"\n  {nombre}")
        if len(notas) == 0:
            print("    Sin notas registradas.")
        for calificacion in notas:
            print("    " + texto_calificacion(calificacion))
        print(f"    Promedio: {formatear_promedio(promedio)}  {texto_estado(promedio)}")
    promedio_curso = funciones.promedio_del_curso(datos, curso)
    print(f"\nPromedio del curso: {formatear_promedio(promedio_curso)}")
    pausar()


def registrar_fallas(datos, docente, curso):
    """Pregunta por cada estudiante si faltó a la clase de una fecha."""
    mostrar_titulo("REGISTRAR FALLAS - " + funciones.descripcion_curso(datos, curso))
    estudiantes = funciones.estudiantes_del_curso(datos, curso)
    if len(estudiantes) == 0:
        print("No hay estudiantes matriculados.")
        pausar()
        return
    fecha = leer_fecha("Fecha de la clase (AAAA-MM-DD): ")
    registradas = 0
    for usuario, nombre, rol in estudiantes:
        if funciones.existe_falla(datos, curso, usuario, fecha):
            print(f"  {nombre}: ya tiene una falla registrada el {fecha}.")
        elif leer_si_no(f"  ¿{nombre} faltó a clase? (s/n): "):
            exito, mensaje = funciones.registrar_falla(datos, curso, docente, usuario, fecha)
            if exito:
                guardar(datos)
                registradas = registradas + 1
            else:
                print("    " + mensaje)
    print(f"\nFallas registradas y guardadas para el {fecha}: {registradas}")
    pausar()


def texto_fallas(fechas):
    """Texto como '2 (2026-09-07, 2026-09-16)' o '0 (sin fallas)'."""
    if len(fechas) == 0:
        return "0 (sin fallas)"
    return f"{len(fechas)} ({', '.join(fechas)})"


def mostrar_fallas_curso(datos, curso):
    """Muestra las fallas de cada estudiante del curso."""
    mostrar_titulo("FALLAS - " + funciones.descripcion_curso(datos, curso))
    for usuario, nombre, rol in funciones.estudiantes_del_curso(datos, curso):
        fechas = funciones.fallas_del_estudiante(datos, curso, usuario)
        print(f"  {nombre}: {texto_fallas(fechas)}")
    pausar()


def modificar_informacion_curso(datos, docente, curso):
    """Cambia el aula y la descripción del curso, con confirmación."""
    mostrar_titulo("MODIFICAR INFORMACIÓN - " + funciones.descripcion_curso(datos, curso))
    print("Aula actual: " + curso[config.CURSO_AULA])
    print("Descripción actual: " + curso[config.CURSO_DESCRIPCION])
    print("\nEscriba los nuevos valores (Enter = dejar el valor actual).")
    aula = leer_texto("Nueva aula: ", True)
    if aula == "":
        aula = curso[config.CURSO_AULA]
    descripcion = leer_texto("Nueva descripción: ", True)
    if descripcion == "":
        descripcion = curso[config.CURSO_DESCRIPCION]
    if leer_si_no("¿Guardar los cambios? (s/n): "):
        exito, mensaje = funciones.modificar_informacion_curso(curso, docente, aula, descripcion)
        print(mensaje)
        if exito:
            guardar(datos)
    else:
        print("No se hizo ningún cambio.")
    pausar()


# ---------------------------------------------------------------------------
# Menú del estudiante
# ---------------------------------------------------------------------------

OPCIONES_ESTUDIANTE = (
    "Consultar mis cursos",
    "Consultar mis notas",
    "Consultar mis promedios",
    "Consultar mis fallas",
    "Consultar mis horarios",
    "Consultar plan de estudios",
    "Consultar historial académico",
    "Generar recomendaciones académicas",
    "Cerrar sesión",
)


def menu_estudiante(datos, estudiante):
    """Muestra el menú del estudiante hasta que cierre sesión."""
    usuario = estudiante[config.USUARIO_USUARIO]
    nombre = estudiante[config.USUARIO_NOMBRE]
    while True:
        opcion = mostrar_menu("MENÚ ESTUDIANTE - " + nombre, "", OPCIONES_ESTUDIANTE)
        if opcion == 9:
            return
        if opcion == 1:
            mostrar_mis_cursos(datos, usuario)
        elif opcion == 2:
            mostrar_mis_notas(datos, usuario)
        elif opcion == 3:
            mostrar_mis_promedios(datos, usuario)
        elif opcion == 4:
            mostrar_mis_fallas(datos, usuario)
        elif opcion == 5:
            cursos = funciones.cursos_del_estudiante(datos, usuario)
            mostrar_horario("MI HORARIO SEMANAL", funciones.horario_semanal(datos, cursos))
        elif opcion == 6:
            mostrar_plan_estudios(datos, usuario)
        elif opcion == 7:
            mostrar_historial(datos, usuario, nombre)
        elif opcion == 8:
            generar_recomendaciones(datos, usuario)


def mostrar_mis_cursos(datos, usuario):
    """Muestra los cursos del estudiante y el total de créditos."""
    mostrar_titulo("MIS CURSOS - Periodo " + config.PERIODO_ACTUAL)
    cursos = funciones.cursos_del_estudiante(datos, usuario)
    if len(cursos) == 0:
        print("No estás matriculado en ningún curso.")
    total = 0
    for curso in cursos:
        mostrar_informacion_curso(datos, curso)
        asignatura = funciones.buscar_asignatura(datos, curso[config.CURSO_ASIGNATURA])
        total = total + asignatura[config.ASIGNATURA_CREDITOS]
    print(f"\nTotal de créditos inscritos: {total}")
    pausar()


def mostrar_mis_notas(datos, usuario):
    """Muestra las notas y el promedio del estudiante en cada curso."""
    mostrar_titulo("MIS NOTAS - Periodo " + config.PERIODO_ACTUAL)
    for curso in funciones.cursos_del_estudiante(datos, usuario):
        mostrar_subtitulo(funciones.descripcion_curso(datos, curso))
        notas = funciones.notas_del_estudiante(datos, curso, usuario)
        if len(notas) == 0:
            print("  Aún no tienes notas en este curso.")
        for calificacion in notas:
            print("  " + texto_calificacion(calificacion))
        promedio = funciones.promedio_en_curso(datos, curso, usuario)
        print(f"  Promedio: {formatear_promedio(promedio)}  {texto_estado(promedio)}")
    pausar()


def mostrar_mis_promedios(datos, usuario):
    """Muestra el promedio de cada curso, del periodo y el acumulado."""
    mostrar_titulo("MIS PROMEDIOS")
    mostrar_subtitulo("Periodo actual (" + config.PERIODO_ACTUAL + ")")
    for curso in funciones.cursos_del_estudiante(datos, usuario):
        promedio = funciones.promedio_en_curso(datos, curso, usuario)
        print(f"  {funciones.descripcion_curso(datos, curso)}: {formatear_promedio(promedio)}")
    promedio_periodo = funciones.promedio_periodo(datos, usuario)
    print(f"  Promedio del periodo: {formatear_promedio(promedio_periodo)}")
    mostrar_subtitulo("Periodos anteriores")
    acumulado = funciones.promedio_acumulado(datos, usuario)
    print(f"  Promedio acumulado (ponderado por créditos): {formatear_promedio(acumulado)}")
    print(f"  Créditos aprobados: {funciones.creditos_aprobados(datos, usuario)}")
    pausar()


def mostrar_mis_fallas(datos, usuario):
    """Muestra las fallas del estudiante en cada curso."""
    mostrar_titulo("MIS FALLAS - Periodo " + config.PERIODO_ACTUAL)
    for curso in funciones.cursos_del_estudiante(datos, usuario):
        fechas = funciones.fallas_del_estudiante(datos, curso, usuario)
        print(f"  {funciones.descripcion_curso(datos, curso)}: {texto_fallas(fechas)}")
    pausar()


def texto_prerrequisitos(datos, asignatura):
    """Devuelve los prerrequisitos de la asignatura como texto."""
    prerrequisitos = asignatura[config.ASIGNATURA_PRERREQUISITOS]
    if len(prerrequisitos) == 0:
        texto = "ninguno"
    else:
        nombres = []
        for codigo in prerrequisitos:
            nombres.append(funciones.nombre_de_asignatura(datos, codigo) + " (" + codigo + ")")
        texto = ", ".join(nombres)
    if not asignatura[config.ASIGNATURA_VERIFICADOS]:
        texto = texto + " [pendiente de verificación]"
    return texto


def mostrar_plan_estudios(datos, usuario):
    """Muestra el plan por semestre con el estado de cada asignatura."""
    aprobadas = funciones.asignaturas_aprobadas(datos, usuario)
    reprobadas = funciones.asignaturas_reprobadas(datos, usuario)
    en_curso = funciones.asignaturas_en_curso(datos, usuario)
    mostrar_titulo("PLAN DE ESTUDIOS - Ciencias de la Computación")
    semestre_anterior = 0
    for asignatura in funciones.ordenar_por_semestre(datos[config.TABLA_ASIGNATURAS]):
        semestre = asignatura[config.ASIGNATURA_SEMESTRE]
        if semestre != semestre_anterior:
            semestre_anterior = semestre
            mostrar_subtitulo(f"Semestre {semestre}")
        estado = funciones.estado_asignatura(asignatura, aprobadas, reprobadas, en_curso)
        print(f"  [{estado}] {texto_asignatura(asignatura)}")
        print(f"      {asignatura[config.ASIGNATURA_TIPO]}. Prerrequisitos: "
              + texto_prerrequisitos(datos, asignatura))
    print("\nFuente: malla curricular de Ciencias de la Computación, UNAL sede Bogotá"
          + " (Acuerdo 487 de 2022).")
    pausar()


def mostrar_historial(datos, usuario, nombre):
    """Muestra las notas finales de periodos anteriores."""
    mostrar_titulo("HISTORIAL ACADÉMICO - " + nombre)
    registros = funciones.historial_del_estudiante(datos, usuario)
    if len(registros) == 0:
        print("Aún no tienes asignaturas cursadas en periodos anteriores.")
    periodo_anterior = ""
    for estudiante, codigo, periodo, nota in registros:
        if periodo != periodo_anterior:
            periodo_anterior = periodo
            mostrar_subtitulo("Periodo " + periodo)
        if funciones.es_aprobada(nota):
            estado = "Aprobada"
        else:
            estado = "Reprobada"
        asignatura = funciones.buscar_asignatura(datos, codigo)
        print(f"  {texto_asignatura(asignatura)} - Nota: {formatear_nota(nota)} - {estado}")
    print(f"\nCréditos aprobados: {funciones.creditos_aprobados(datos, usuario)}")
    acumulado = funciones.promedio_acumulado(datos, usuario)
    print(f"Promedio acumulado (ponderado por créditos): {formatear_promedio(acumulado)}")
    pausar()


def generar_recomendaciones(datos, usuario):
    """Pide enfoque y carga, y muestra las asignaturas recomendadas."""
    mostrar_titulo("RECOMENDADOR ACADÉMICO")
    print("Sugiere asignaturas con reglas sencillas: no usa inteligencia artificial.")
    nombres_enfoques = []
    for codigo, nombre in config.ENFOQUES:
        nombres_enfoques.append(nombre)
    posicion = elegir_de_lista("¿Cuál es tu enfoque profesional?", nombres_enfoques)
    if posicion is None:
        return
    enfoque = config.ENFOQUES[posicion][0]
    textos_cargas = []
    for nombre, creditos in config.CARGAS_ACADEMICAS:
        textos_cargas.append(f"{nombre} (hasta {creditos} créditos)")
    posicion = elegir_de_lista("¿Qué carga académica deseas asumir?", textos_cargas)
    if posicion is None:
        return
    nombre_carga, limite = config.CARGAS_ACADEMICAS[posicion]
    resultado = funciones.recomendar_asignaturas(datos, usuario, enfoque, limite)
    mostrar_titulo("RECOMENDACIONES PARA EL PRÓXIMO PERIODO")
    print(f"  Enfoque: {funciones.nombre_enfoque(enfoque)}")
    print(f"  Carga: {nombre_carga} (hasta {limite} créditos)")
    mostrar_recomendaciones(resultado, limite)
    pausar()


def mostrar_recomendaciones(resultado, limite):
    """Muestra las recomendadas con sus razones y las que no cupieron."""
    recomendadas, no_caben, creditos_usados = resultado
    if len(recomendadas) == 0 and len(no_caben) == 0:
        print("\nNo hay asignaturas disponibles: ya aprobaste o estás cursando todas las")
        print("asignaturas del plan cuyos prerrequisitos cumples.")
        return
    numero = 0
    for asignatura, razones in recomendadas:
        numero = numero + 1
        print(f"\n  {numero}. {texto_asignatura(asignatura)}")
        for razon in razones:
            print("     - " + razon)
    print(f"\nTotal recomendado: {creditos_usados} de {limite} créditos.")
    if creditos_usados < limite and len(no_caben) == 0:
        print("No hay más asignaturas disponibles: las demás ya las aprobaste, las estás")
        print("cursando o todavía les faltan prerrequisitos.")
    if len(no_caben) > 0:
        print("\nTambién podrías cursar estas, pero superan tu carga:")
        for asignatura in no_caben:
            print("  - " + texto_asignatura(asignatura))


# ---------------------------------------------------------------------------
# Inicio de sesión y programa principal
# ---------------------------------------------------------------------------

def iniciar_sesion(datos):
    """Pide el usuario hasta encontrarlo. Devuelve su registro, o None para salir."""
    mostrar_titulo(config.NOMBRE_SISTEMA)
    print("  " + config.NOMBRE_UNIVERSIDAD)
    print("  " + config.NOMBRE_PROGRAMA)
    print("  Periodo académico " + config.PERIODO_ACTUAL)
    while True:
        nombre = input("\nNombre de usuario (o 'salir' para terminar): ").strip().lower()
        if nombre == config.PALABRA_SALIR:
            return None
        usuario = funciones.buscar_usuario(datos, nombre)
        if nombre == "":
            print("Escriba un nombre de usuario.")
        elif usuario is None:
            print("Usuario no encontrado. Revise el nombre e intente de nuevo.")
        else:
            return usuario


def main():
    """Carga los datos y repite: iniciar sesión, usar el menú y cerrar sesión."""
    datos, error = almacenamiento.cargar_datos(config.ARCHIVO_DATOS)
    if datos is None:
        print("ERROR: " + error)
        print("El programa se cerrará sin modificar el archivo.")
        return
    while True:
        usuario = iniciar_sesion(datos)
        if usuario is None:
            print("\nGracias por usar el sistema. ¡Hasta pronto!")
            return
        if usuario[config.USUARIO_ROL] == "docente":
            menu_docente(datos, usuario)
        else:
            menu_estudiante(datos, usuario)
        print("\nSesión cerrada. Hasta pronto, " + usuario[config.USUARIO_NOMBRE] + ".")


if __name__ == "__main__":
    main()
