# Contribuciones

Comparación entre dos versiones del proyecto:

- **Tomás Sandoval:** la versión inicial. Son los commits `1baaa75` y `424d46a` del repositorio y el zip `sistema_academico_unal` (archivos del 27 de noviembre de 2026).
- **Daniel Ferrer:** la versión que está ahora en el repositorio.

## Resumen

Inicialmente Tomás planteó la estructura del programa, algunos archivos .txt y .py que se iban a usar después. Luego subió una versión ya completa en la que todos trabajarón pero luego Daniel subió una versión mejorada y con algunos cambios en los que todos colaborarón.

| | 1er programa | 2do programa |
|---|---|---|
| Código Python | 6 archivos, 528 líneas (`main.py` + paquete `programa/`) | 6 archivos, 2141 líneas |
| Documentación | `README.md` (35 líneas) | `README.md` (141 líneas) + `docs/` (11 documentos, ~1800 líneas) |
| Datos | 8 archivos `.txt` en `datos/`, separados por `\|` | `datos_iniciales.py` + un archivo JSON cifrado que se crea al ejecutar |
| Pruebas | No tiene | `pruebas.py` (48 comprobaciones) |
| Usuarios | Estudiantes que se registran con contraseña | 4 docentes y 7 estudiantes precargados, sin contraseña |
| Programas | CC, MAT y EST (datos inventados) | Ciencias de la Computación (15 asignaturas de la malla oficial de la UNAL) |

---

## Tomás sandoval

### En el repositorio

- `1baaa75` Initial commit: `.gitattributes`.
- `424d46a` Creación de archivos: estructura `src/` (`main.py`, `horario.py`, `registro.py`, `usuarios.py`) y `datos/` (`asistencias.txt`, `materias.txt`, `notas.txt`). Los 7 archivos estaban vacíos.

## Versión del zip - 1er programa

| Archivo | Qué hace |
|---------|----------|
| `main.py` | Menú de acceso (iniciar sesión, registrarse) y menú del estudiante con 13 opciones. |
| `programa/usuarios.py` | Registro e inicio de sesión. Las contraseñas se guardan con hash PBKDF2-HMAC-SHA256 y sal aleatoria. Clase `Usuario` con programa, semestre y materias aprobadas. |
| `programa/materias.py` | Clase `Materia` (`dataclass`). Carga materias, prerrequisitos, correquisitos y agrupaciones. Calcula las materias disponibles según prerrequisitos. |
| `programa/recomendaciones.py` | Recomienda materias hasta 16 créditos, ordenadas por semestre y con las optativas al final. Calcula el progreso de créditos por agrupación. |
| `programa/horario.py` | Grupos y sesiones (`dataclass`). Detecta cruces de horario, agrega y quita grupos y genera combinaciones de horario sin cruces (*backtracking*, máximo 10). Guarda el horario de cada usuario en `datos/horario_<usuario>.txt`. |
| `programa/registro.py` | Registra notas (0 a 5) y asistencia (P presente, F falla, E excusa). |
| `datos/*.txt` | Materias, prerrequisitos, correquisitos, agrupaciones y grupos de prueba para tres programas (CC, MAT y EST), con códigos inventados (`CC101`, `MAT201`, etc.). |
| `README.md` | Cómo ejecutarlo, funciones, formato de archivos y limitaciones. |
| `.gitignore` | Ignora `__pycache__/`, `*.pyc`, `datos/usuarios.txt` y `datos/horario_*.txt`. |

---


## 2do programa

### Archivos nuevos

| Archivo | Qué hace |
|---------|----------|
| `main.py` | Todo lo que se ve en pantalla: inicio de sesión solo con usuario, menú del docente (11 opciones) y menú del estudiante (9 opciones). Valida todas las entradas y maneja `Ctrl+C`. |
| `funciones.py` | Toda la lógica, sin `input()` ni `print()`: búsquedas, promedios, fallas, horario semanal, historial, estado de cada asignatura, registro y modificación de notas y fallas, validación de entradas y recomendador. |
| `almacenamiento.py` | Guarda los datos en un único archivo JSON cifrado con César (`datos_cifrados.txt`). La escritura es atómica (archivo temporal y `os.replace`) y valida las tablas al cargar. |
| `config.py` | Constantes: escala de notas (0.0 a 5.0, se aprueba con 3.0), clave y alfabeto del César, días, roles, 7 enfoques profesionales y cargas académicas (Baja 10, Moderada 15 y Alta 20 créditos). |
| `datos_iniciales.py` | Datos de ejemplo: 11 usuarios, 15 asignaturas, 8 cursos, 20 calificaciones, 7 fallas y 33 registros de historial. |
| `pruebas.py` | 48 comprobaciones automáticas: cifrado, datos iniciales, promedios, validaciones, registros, recomendador, almacenamiento y revisión de las restricciones de estilo (sin clases, sin `lambda`, sin comprensiones, solo los módulos `os`, `datetime` y `json`). |
| `README.md` | Reescrito: cómo ejecutar, usuarios de prueba, funcionalidades por rol, persistencia, recomendador, cifrado, fuente de los datos y limitaciones. |
| `docs/00` a `docs/10` | Planificación: requisitos funcionales y no funcionales, estructura, estructuras de datos, autenticación, almacenamiento, recomendador, módulos, tareas y plan de pruebas. `00_resumen.md` explica qué cambió entre la Fase 1 y la Fase 3. |

### Funcionalidad nueva

- **Rol docente:** consultar sus cursos y estudiantes; registrar, modificar y consultar calificaciones; registrar y consultar fallas; ver su horario semanal; modificar el aula y la descripción de sus cursos.
- **Rol estudiante:** cursos, notas, promedios (de cada curso, del periodo y acumulado ponderado por créditos), fallas, horario, plan de estudios con estado (APROBADA, CURSANDO, REPROBADA, BLOQUEADA o DISPONIBLE) e historial académico.
- **Recomendador con enfoque y carga:** el estudiante elige uno de 7 enfoques y una carga académica. Primero se recomiendan las asignaturas del enfoque, y cada recomendación muestra sus motivos.
- **Datos reales del plan:** códigos, nombres y créditos oficiales de la malla de Ciencias de la Computación de la UNAL (Acuerdo 487 de 2022). Los prerrequisitos de las 3 optativas están marcados como pendientes de verificación.
- **Persistencia cifrada** con César, documentada como demostración educativa.
- **Pruebas automáticas.**

### Lo que quitó del 1er programa

- Registro de usuarios y contraseñas con hash PBKDF2. Ahora solo se pide el nombre de usuario.
- Los programas MAT y EST. Solo queda Ciencias de la Computación.
- Correquisitos y progreso por agrupaciones.
- El armado de horario por grupos, con detección de cruces y generación de combinaciones.
- La asistencia con excusa (E). Ahora solo se registran fallas.
- El registro manual de materias aprobadas. El historial viene precargado.
- Los archivos `.txt` separados por `|` y el `.gitignore`.

El primer programa usa clases, `dataclass`, `lambda`, comprensiones, `pathlib` y `hashlib`. La de Daniel cumple restricciones que prohíben todo eso (están en `docs/02_requisitos_no_funcionales.md` y las revisa `pruebas.py`). Esto podría explicar por qué la reescribió en vez de modificarla.

### Lo que conservó o adaptó del 1er programa

No hay líneas de código copiadas, pero sí ideas y datos parecidos:

| Idea | 1er programa | 2do programa |
|------|-------|--------|
| Asignaturas disponibles | `materias_disponibles`: excluye aprobadas y en curso, exige todos los prerrequisitos aprobados | `asignaturas_candidatas`: misma regla |
| Recomendador | `recomendar_materias`: ordena por semestre y agrega mientras no pase de 16 créditos | `recomendar_asignaturas`: mismo método voraz, con enfoque, límite variable y motivos |
| Notas | De 0 a 5; acepta coma decimal | De 0.0 a 5.0 con un decimal; acepta coma |
| Periodo | `2026-2` | `2026-2` |
| Ubicación de los datos | Junto al código (`Path(__file__).parent`) | Junto al código (`os.path.dirname(__file__)`) |
| Asignaturas en común | Fundamentos de matemáticas, Cálculo diferencial e integral, Álgebra lineal, Introducción a las ciencias de la computación, Estructuras de datos, Algoritmos y Probabilidad, con códigos inventados | Las mismas, con códigos oficiales |
| Prerrequisitos en común | Cálculo integral ← Cálculo diferencial · Algoritmos ← Estructuras de datos · Probabilidad ← Cálculo integral | Los mismos (en la malla oficial también son así) |

Algunas franjas horarias coinciden. Pueden ser coincidencia, porque son bloques de 2 horas comunes:

| Curso del 1er programa| Franja | Grupo del 1er programa con la misma franja |
|-----------------|--------|------------------------------------|
| C02 Introducción a las ciencias de la computación | Martes y jueves 09:00-11:00 | CC102 (misma materia) |
| C01 Cálculo diferencial, Aula 101 | Lunes y miércoles 07:00-09:00 | CC101 Fundamentos, Aula 101 |
| C04 Álgebra lineal básica | Martes y jueves 07:00-09:00 | CC103 Cálculo diferencial, grupo 2 |
| C07 Probabilidad | Lunes y miércoles 14:00-16:00 | CC301 Algoritmos |

---
## Distribución de trabajo 1er archivo.
### Tomás Sandoval
En esta primera versión del programa Tomás copntribuyó con los archivos:

-horario.py(Archivo que gestiona todo lo relacionado con los horarios, registrar horarios, buscador de grupos, analizar si dos materias se chocan).
-recomendaciones.py(Dos funciones que analizan los criterios de las materias, como créditos , si ya estan aprobadas, si cumplen con las necesidades del usuario).
-materias.py(Varias funciones para cargar, mostrar materias).

### Daniel Ferrer
Daniel contribuyó con los archivos:

-registro.py(Se encarga de los registros de asistencias y notas, y los muestra a los estudiantes).
-usuarios.py(Se encarga de registrar y autenticar usuarios, usa las libreria hashlib para encriptar las contraseñas).

### Matias Castiblanco
Matias contribuyó con el archivo:

-main.py(Se encarga del funcionamiento del programa, todas las funciones de los demás archivos se usan acá. También plantea la interfaz del programa y el funcionamiento del menú).

## Distribución de trabajo 2do archivo.
### Tomás Sandoval
En esta segunda versión del programa Tomás copntribuyó con los archivos:

-datos_iniciales.py(Archivo con funiones que retornan listas de diccionarios con lo s dato inicales como usuarios y materias).
-funciones.py, en los apartados de: búsquedas, cursos, horarios, historial y plan de estudios, recomendador académico().

### Daniel Ferrer
Daniel contribuyó con los archivos:

-config.py(SOn datos necesarios para todo el proyecto).
-almacenamiento.py(Se encarga de gestionar los datos, cifrarlos, cargarlos, leerlos y guardarlos).
-funciones.py, en los apartados Notas y promedios, fallas, cambios que hace el docente, validacioón de lo que escribe el usuario.

### Matias Castiblanco
Matias contribuyó con el archivo:

-main.py(Se encarga del funcionamiento del programa, todas las funciones de los demás archivos se usan acá. También plantea la interfaz del programa y el funcionamiento del menú).

## Ajustes de integración (no son de Tomás ni de Daniel)

Se hicieron al subir la versión de Daniel al repositorio y todavía no tienen commit:

- Se borraron los 7 archivos vacíos de `src/` y `datos/` del commit `424d46a`.
- Se quitó la carpeta `.kiro/` y la carpeta contenedora `gestion_academica/`, así que los archivos quedaron en la raíz.
- Se corrigieron en `README.md` y `docs/` las rutas a `gestion_academica/` y las referencias a `.kiro`.
- Se borraron archivos `.DS_Store` y `__pycache__`.
