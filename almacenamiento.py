"""Guarda y carga los datos en un archivo de texto cifrado con César.

Formato: una línea por registro y los campos separados por "|". La primera
palabra dice la tabla. Las listas dentro de un campo se separan con ",".
    curso|C01|2016377|mrodriguez|2026-2|Aula 101|Lunes 07:00-09:00|...

AVISO: el César es solo educativo. Con 75 claves posibles se descifra fácil.
"""

import config
import datos_iniciales


# Nombre de cada tabla en el archivo, en el mismo orden de 'datos'.
NOMBRES_TABLAS = ("usuario", "asignatura", "curso", "calificacion", "falla", "historial")


# ---------------------------------------------------------------------------
# Cifrado César
# ---------------------------------------------------------------------------

def cifrar_texto(texto, desplazamiento):
    """Mueve cada carácter del alfabeto 'desplazamiento' posiciones."""
    alfabeto = config.ALFABETO_CESAR
    resultado = ""
    for caracter in texto:
        posicion = alfabeto.find(caracter)
        if posicion == -1:
            resultado = resultado + caracter   # no está en el alfabeto: no cambia
        else:
            # El % hace que después de la última letra se vuelva a la primera.
            nueva_posicion = (posicion + desplazamiento) % len(alfabeto)
            resultado = resultado + alfabeto[nueva_posicion]
    return resultado


def descifrar_texto(texto, desplazamiento):
    """Descifra moviendo los caracteres hacia atrás."""
    return cifrar_texto(texto, -desplazamiento)


# ---------------------------------------------------------------------------
# De datos a texto
# ---------------------------------------------------------------------------

def valor_a_texto(valor):
    """Convierte un campo (texto, número, lógico o lista) en texto."""
    if valor is True:
        return "si"
    if valor is False:
        return "no"
    if type(valor) == list:
        return ",".join(valor)
    return str(valor)


def registro_a_linea(numero_tabla, registro):
    """Arma la línea de texto de un registro."""
    campos = [NOMBRES_TABLAS[numero_tabla]]
    for valor in registro:
        campos.append(valor_a_texto(valor))
    return "|".join(campos)


def datos_a_texto(datos):
    """Convierte todas las tablas en un solo texto, una línea por registro."""
    lineas = []
    for numero_tabla in range(len(datos)):
        for registro in datos[numero_tabla]:
            lineas.append(registro_a_linea(numero_tabla, registro))
    return "\n".join(lineas)


# ---------------------------------------------------------------------------
# De texto a datos
# ---------------------------------------------------------------------------

def texto_a_lista(texto):
    """Separa un campo de lista. Un campo vacío es una lista vacía."""
    if texto == "":
        return []
    return texto.split(",")


def es_decimal(texto):
    """Indica si el texto es un número como 4 o 4.5."""
    return texto.replace(".", "", 1).isdigit()


def linea_a_registro(campos):
    """Devuelve (numero_tabla, registro) de una línea, o (-1, None) si está dañada."""
    tabla = campos[0]
    c = campos[1:]
    if tabla == "usuario" and len(c) == 3:
        return (config.TABLA_USUARIOS, c)
    if tabla == "asignatura" and len(c) == 8 and c[2].isdigit() and c[3].isdigit():
        asignatura = [c[0], c[1], int(c[2]), int(c[3]), c[4],
                      texto_a_lista(c[5]), c[6] == "si", texto_a_lista(c[7])]
        return (config.TABLA_ASIGNATURAS, asignatura)
    if tabla == "curso" and len(c) == 8:
        curso = [c[0], c[1], c[2], c[3], c[4], texto_a_lista(c[5]), c[6], texto_a_lista(c[7])]
        return (config.TABLA_CURSOS, curso)
    if tabla == "calificacion" and len(c) == 4 and es_decimal(c[3]):
        return (config.TABLA_CALIFICACIONES, [c[0], c[1], c[2], float(c[3])])
    if tabla == "falla" and len(c) == 3:
        return (config.TABLA_FALLAS, c)
    if tabla == "historial" and len(c) == 4 and es_decimal(c[3]):
        return (config.TABLA_HISTORIAL, [c[0], c[1], c[2], float(c[3])])
    return (-1, None)


def texto_a_datos(texto):
    """Convierte el texto del archivo en 'datos'. Devuelve (datos, mensaje_de_error)."""
    datos = [[], [], [], [], [], []]
    lineas = texto.split("\n")
    for i in range(len(lineas)):
        if lineas[i] != "":
            numero_tabla, registro = linea_a_registro(lineas[i].split("|"))
            if registro is None:
                return (None, "La línea " + str(i + 1) + " del archivo de datos está dañada.")
            datos[numero_tabla].append(registro)
    return (datos, "")


# ---------------------------------------------------------------------------
# Archivo
# ---------------------------------------------------------------------------

def guardar_datos(datos, ruta):
    """Cifra los datos y los escribe en el archivo (reemplaza lo que tenía)."""
    texto = cifrar_texto(datos_a_texto(datos), config.DESPLAZAMIENTO_CESAR)
    archivo = open(ruta, "w", encoding="utf-8")
    archivo.write(texto)
    archivo.close()


def leer_archivo(ruta):
    """Devuelve el texto del archivo, o "" si no existía."""
    # El modo "a" crea el archivo si no existe y no borra lo que ya tiene.
    archivo = open(ruta, "a", encoding="utf-8")
    archivo.close()
    archivo = open(ruta, "r", encoding="utf-8")
    texto = archivo.read()
    archivo.close()
    return texto


def cargar_datos(ruta):
    """Carga los datos. La primera vez guarda los de ejemplo. Devuelve (datos, error)."""
    texto = leer_archivo(ruta)
    if texto == "":
        datos = datos_iniciales.obtener_datos_iniciales()
        guardar_datos(datos, ruta)
        return (datos, "")
    return texto_a_datos(descifrar_texto(texto, config.DESPLAZAMIENTO_CESAR))
