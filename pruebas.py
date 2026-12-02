"""Pruebas automáticas. Ejecutar con:  python3 pruebas.py

Cada prueba muestra [OK] o [FALLÓ]. No tocan el archivo de datos del programa.
"""

import almacenamiento
import config
import datos_iniciales
import funciones


def verificar(nombre, condicion):
    """Muestra si la prueba pasó. Devuelve 0 si pasó y 1 si falló."""
    if condicion:
        print(f"[OK]    {nombre}")
        return 0
    print(f"[FALLÓ] {nombre}")
    return 1


def buscar_curso(datos, codigo):
    """Devuelve el curso con ese código."""
    for curso in datos[config.TABLA_CURSOS]:
        if curso[config.CURSO_CODIGO] == codigo:
            return curso
    return None


def codigos(asignaturas):
    """Devuelve los códigos de una lista de asignaturas."""
    resultado = []
    for asignatura in asignaturas:
        resultado.append(asignatura[config.ASIGNATURA_CODIGO])
    return resultado


# ---------------------------------------------------------------------------
# Cifrado y almacenamiento
# ---------------------------------------------------------------------------

def probar_cifrado():
    """Pruebas del cifrado César."""
    print("\n--- Cifrado César ---")
    clave = config.DESPLAZAMIENTO_CESAR
    texto = "curso|C01|Cálculo, ñÑ zZ9Ü"
    cifrado = almacenamiento.cifrar_texto(texto, clave)
    fallos = 0
    fallos = fallos + verificar("cifrar 'Hola' con 7 da 'Ñvrh'",
                                almacenamiento.cifrar_texto("Hola", 7) == "Ñvrh")
    fallos = fallos + verificar("el texto cifrado es distinto", cifrado != texto)
    fallos = fallos + verificar("descifrar devuelve el original",
                                almacenamiento.descifrar_texto(cifrado, clave) == texto)
    fallos = fallos + verificar("los signos | , . - no cambian",
                                almacenamiento.cifrar_texto("|,.- ", clave) == "|,.- ")
    fallos = fallos + verificar("después de la última letra se vuelve al inicio",
                                almacenamiento.cifrar_texto("Ü", 1) == "a")
    return fallos


def probar_almacenamiento():
    """Pruebas de convertir los datos a texto y de vuelta."""
    print("\n--- Almacenamiento ---")
    datos = datos_iniciales.obtener_datos_iniciales()
    texto = almacenamiento.datos_a_texto(datos)
    recuperados, error = almacenamiento.texto_a_datos(texto)
    danados, error_danado = almacenamiento.texto_a_datos(texto + "\ncalificacion|C01|x|y|abc")
    fallos = 0
    fallos = fallos + verificar("texto -> datos devuelve los mismos datos", recuperados == datos)
    fallos = fallos + verificar("las listas y los lógicos se guardan bien",
                                "|2016696,2015178|no|IA,DAT" in texto)
    fallos = fallos + verificar("una línea dañada se informa con su número",
                                danados is None and "línea" in error_danado)
    return fallos


# ---------------------------------------------------------------------------
# Lógica
# ---------------------------------------------------------------------------

def probar_promedios():
    """Pruebas de promedios y aprobación."""
    print("\n--- Promedios ---")
    datos = datos_iniciales.obtener_datos_iniciales()
    c01 = buscar_curso(datos, "C01")
    acumulado = funciones.promedio_acumulado(datos, "lmartinez")
    fallos = 0
    fallos = fallos + verificar("promedio de [4.0, 4.5] es 4.25",
                                funciones.promedio([4.0, 4.5]) == 4.25)
    fallos = fallos + verificar("promedio de una lista vacía es None",
                                funciones.promedio([]) is None)
    fallos = fallos + verificar("3.0 aprueba y 2.99 no",
                                funciones.es_aprobada(3.0) and not funciones.es_aprobada(2.99))
    fallos = fallos + verificar("promedio de Sofía en C01 es 4.25",
                                funciones.promedio_en_curso(datos, c01, "sramirez") == 4.25)
    fallos = fallos + verificar("promedio acumulado de Laura es 3.91",
                                round(acumulado, 2) == 3.91)
    fallos = fallos + verificar("Laura tiene 33 créditos aprobados",
                                funciones.creditos_aprobados(datos, "lmartinez") == 33)
    fallos = fallos + verificar("Juan reprobó Cálculo diferencial",
                                funciones.asignaturas_reprobadas(datos, "jperez") == ["2016377"])
    fallos = fallos + verificar("Laura ya no tiene reprobadas",
                                funciones.asignaturas_reprobadas(datos, "lmartinez") == [])
    return fallos


def probar_validaciones():
    """Pruebas de lo que escribe el usuario."""
    print("\n--- Validación de entradas ---")
    todas_invalidas = True
    for texto in ("4.55", "5.1", "-1", "abc", "nan", "", "4.", "1.2.3"):
        if funciones.convertir_nota(texto) is not None:
            todas_invalidas = False
    fallos = 0
    fallos = fallos + verificar("'4,5' y '4.5' se aceptan como 4.5",
                                funciones.convertir_nota("4,5") == 4.5
                                and funciones.convertir_nota("4.5") == 4.5)
    fallos = fallos + verificar("se rechazan notas mal escritas o fuera de rango",
                                todas_invalidas)
    fallos = fallos + verificar("se rechazan fechas que no existen o mal escritas",
                                funciones.convertir_fecha("2026-02-30") is None
                                and funciones.convertir_fecha("2026-13-01") is None
                                and funciones.convertir_fecha("30-11-2026") is None)
    fallos = fallos + verificar("se acepta el 29 de febrero de un año bisiesto",
                                funciones.convertir_fecha("2024-02-29") == "2024-02-29"
                                and funciones.convertir_fecha("2025-02-29") is None)
    fallos = fallos + verificar("las opciones de menú fuera de rango se rechazan",
                                funciones.convertir_opcion("3", 1, 9) == 3
                                and funciones.convertir_opcion("10", 1, 9) is None
                                and funciones.convertir_opcion("x", 1, 9) is None)
    fallos = fallos + verificar("un texto con '|' no es válido",
                                not funciones.texto_valido("Aula|2"))
    return fallos


def probar_registros():
    """Pruebas de los cambios que hace el docente."""
    print("\n--- Registro de notas, fallas e información del curso ---")
    datos = datos_iniciales.obtener_datos_iniciales()
    c04 = buscar_curso(datos, "C04")
    c01 = buscar_curso(datos, "C01")
    ajeno = funciones.registrar_calificacion(datos, c04, "jcastillo", "dtorres", "Taller", 4.0)
    repetida = funciones.registrar_calificacion(datos, c04, "mrodriguez", "dtorres",
                                                "parcial 1", 4.0)
    nueva = funciones.registrar_calificacion(datos, c04, "mrodriguez", "dtorres", "Parcial 2", 4.0)
    falla = funciones.registrar_falla(datos, c01, "mrodriguez", "dtorres", "2026-09-07")
    info_ajena = funciones.modificar_informacion_curso(c04, "lnieto", "Aula 9", "Otra")
    info_propia = funciones.modificar_informacion_curso(c04, "mrodriguez", "Aula 305", "Nueva")
    promedio_nuevo = funciones.promedio_en_curso(datos, c04, "dtorres")
    fallos = 0
    fallos = fallos + verificar("un docente no registra notas en cursos ajenos", not ajeno[0])
    fallos = fallos + verificar("no se repite una evaluación (sin importar mayúsculas)",
                                not repetida[0])
    fallos = fallos + verificar("se registra una nota nueva y el promedio queda en 3.4",
                                nueva[0] and promedio_nuevo == 3.4)
    fallos = fallos + verificar("no se repite una falla en la misma fecha", not falla[0])
    fallos = fallos + verificar("solo el docente del curso cambia su información",
                                not info_ajena[0] and info_propia[0]
                                and c04[config.CURSO_AULA] == "Aula 305")
    return fallos


def probar_recomendador():
    """Pruebas del recomendador."""
    print("\n--- Recomendador ---")
    datos = datos_iniciales.obtener_datos_iniciales()
    recomendadas, no_caben, creditos = funciones.recomendar_asignaturas(datos, "nvargas", "IA", 10)
    codigos_ia = []
    for asignatura, razones in recomendadas:
        codigos_ia.append(asignatura[config.ASIGNATURA_CODIGO])
    recomendadas_cien, no_caben_cien, creditos_cien = funciones.recomendar_asignaturas(
        datos, "nvargas", "CIEN", 15)
    primera_cien = recomendadas_cien[0][0]   # cada recomendada es (asignatura, razones)
    fallos = 0
    fallos = fallos + verificar("Natalia, IA, carga baja: IA primero y luego criptografía",
                                codigos_ia == ["2027631", "2027311"])
    fallos = fallos + verificar("Natalia, IA, carga baja: Álgebra lineal numérica no cabe",
                                codigos(no_caben) == ["2028836"] and creditos == 7)
    fallos = fallos + verificar("Natalia, computación científica: primero Álgebra lineal numérica",
                                primera_cien[config.ASIGNATURA_CODIGO] == "2028836")
    return fallos


# ---------------------------------------------------------------------------
# Reglas del curso: solo se usa lo visto en clase
# ---------------------------------------------------------------------------

ARCHIVOS = ("main.py", "config.py", "datos_iniciales.py", "funciones.py", "almacenamiento.py")
PALABRAS_PROHIBIDAS = ("import json", "import os", "import datetime", "try:", "except",
                       "with ", "class ", "lambda", "isinstance", ".items()", ".keys()",
                       "dict(", "continue")


def problemas_de_archivo(nombre):
    """Devuelve las líneas del archivo que usan algo que no se ha visto."""
    archivo = open(nombre, "r", encoding="utf-8")
    lineas = archivo.read().split("\n")
    archivo.close()
    problemas = []
    for i in range(len(lineas)):
        linea = lineas[i].strip()
        if not linea.startswith("#"):
            for palabra in PALABRAS_PROHIBIDAS:
                if palabra in linea:
                    problemas.append(f"{nombre}, línea {i + 1}: {palabra}")
            # Una llave fuera de un f-string sería un diccionario.
            if "{" in linea and 'f"' not in linea and "f'" not in linea:
                problemas.append(f"{nombre}, línea {i + 1}: diccionario")
    return problemas


def probar_reglas():
    """Revisa que el código no use diccionarios, json, os, datetime ni try."""
    print("\n--- Reglas del curso ---")
    problemas = []
    for nombre in ARCHIVOS:
        problemas = problemas + problemas_de_archivo(nombre)
    for problema in problemas:
        print("        revisar: " + problema)
    return verificar("sin diccionarios, json, os, datetime, try ni clases", len(problemas) == 0)


def main():
    """Ejecuta todas las pruebas y muestra cuántas fallaron."""
    print("PRUEBAS AUTOMÁTICAS - Sistema de Gestión Académica")
    fallos = 0
    fallos = fallos + probar_cifrado()
    fallos = fallos + probar_almacenamiento()
    fallos = fallos + probar_promedios()
    fallos = fallos + probar_validaciones()
    fallos = fallos + probar_registros()
    fallos = fallos + probar_recomendador()
    fallos = fallos + probar_reglas()
    print(f"\nResultado: {fallos} pruebas fallidas.")


if __name__ == "__main__":
    main()
