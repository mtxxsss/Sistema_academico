# Sistema académico con recomendación de asignaturas

Proyecto final de Introducción a las Ciencias de la Computación y a la Programación (UNAL, 2026-2).

**Integrantes:** Daniel Ferrer, Tomás Sandoval y [tu nombre].

## Cómo ejecutarlo

Solo se necesita Python 3. Desde la carpeta del proyecto:

```
python3 main.py
```

En Windows es `python main.py`. Hay que estar dentro de la carpeta del proyecto, porque ahí se crea el archivo de datos.

No hay contraseñas: se entra escribiendo el nombre de usuario. Para terminar se escribe `salir`.

| Usuario | Quién es |
|---------|----------|
| `mrodriguez` | Docente de Cálculo diferencial y Álgebra lineal básica |
| `jcastillo` | Docente de Introducción a la programación y Programación orientada a objetos |
| `lnieto` | Docente de Algoritmos y Elementos de computadores |
| `aherrera` | Docente de Probabilidad y Sistemas numéricos |
| `nvargas` | Estudiante de quinto semestre, buenas notas |
| `lmartinez` | Estudiante de cuarto semestre; perdió Sistemas numéricos y la repitió |
| `mgomez` | Estudiante de tercer semestre; está repitiendo Álgebra lineal básica |
| `jperez` | Estudiante de segundo semestre; perdió Cálculo diferencial |
| `vcastro` | Estudiante de segundo semestre; ha pasado todo |
| `sramirez` | Estudiante de primer semestre, sin historial |
| `dtorres` | Estudiante de primer semestre, con notas bajas |

Para correr las pruebas automáticas: `python3 pruebas.py`.

---

## 1. El problema

En la universidad, los profesores necesitan un lugar donde poner notas y fallas, y los estudiantes quieren ver cómo van. Además, al momento de inscribir materias, muchos estudiantes no saben qué pueden ver el siguiente semestre: hay que revisar qué aprobaron, qué les falta y qué prerrequisitos tiene cada materia.

Este programa junta todo eso en la consola. El profesor maneja sus cursos y el estudiante consulta su información y pide una recomendación de materias para el siguiente semestre.

## 2. Diseño

### Qué decidimos

- **Dos tipos de usuario.** El profesor solo ve y cambia sus propios cursos. El estudiante solo ve su propia información.
- **Sin contraseñas.** Se entra con el nombre de usuario, para que el programa sea fácil de probar. Sabemos que en un sistema real esto no sirve.
- **Datos precargados.** No hay administrador: los usuarios, materias, cursos e historial vienen listos desde `datos_iniciales.py`. Desde el programa solo se registran notas, fallas y cambios de aula o descripción de un curso.
- **Un plan de estudios real.** Usamos 15 materias de la malla de Ciencias de la Computación de la UNAL, con sus códigos, nombres y créditos oficiales. Lo demás (profesores, estudiantes, notas, horarios) es inventado.
- **Solo lo que vimos en clase.** Funciones, condicionales, ciclos, cadenas, listas y tuplas. No usamos diccionarios, clases ni módulos externos, para poder explicar cada línea.

### Cómo están organizados los archivos

| Archivo | Para qué sirve |
|---------|----------------|
| `main.py` | Todo lo que se ve en pantalla: el inicio de sesión y los menús. |
| `funciones.py` | Los cálculos: promedios, búsquedas, registrar notas y fallas, validar lo que escribe el usuario y el recomendador. No imprime nada. |
| `almacenamiento.py` | Guardar y leer el archivo de datos, y el cifrado César. |
| `datos_iniciales.py` | Los datos de ejemplo. |
| `config.py` | Valores fijos: la nota para aprobar, la clave del cifrado, los enfoques, etc. |
| `pruebas.py` | Pruebas automáticas. |

Separamos la pantalla de los cálculos como en clase con `main()`: así cada función hace una sola cosa y se puede probar sola.

### Cómo se guardan los datos en memoria

Todo vive en una lista llamada `datos` que tiene 6 tablas: usuarios, materias, cursos, notas, fallas e historial. Cada tabla es una lista de registros, y cada registro también es una lista. Por ejemplo, una nota es:

```
["C01", "sramirez", "Parcial 1", 4.0]
```

Para no tener que recordar que la nota está en la posición 3, en `config.py` hay constantes con el nombre de cada posición. Por eso en el código aparece `calificacion[config.CALIFICACION_NOTA]` en vez de `calificacion[3]`.

### Cómo se guardan los datos en el archivo

Cada registro se escribe en una línea, con los datos separados por `|`. La primera palabra dice a qué tabla pertenece:

```
calificacion|C01|sramirez|Parcial 1|4.0
```

Para guardar usamos `"|".join(...)` y para leer `linea.split("|")`. Antes de escribir el archivo, todo el texto se cifra con César. Por eso no se permite escribir `|` en los textos que digita el profesor.

## 3. La solución

### Lo que puede hacer el profesor

1. Ver sus cursos.
2. Escoger un curso para trabajar con él.
3. Ver los estudiantes del curso.
4. Registrar notas: escribe el nombre de la evaluación (por ejemplo "Parcial 2") y la nota de cada estudiante. Con Enter se salta a alguien.
5. Cambiar una nota ya puesta (el programa pide confirmar).
6. Ver las notas del curso, el promedio de cada estudiante y el del curso.
7. Registrar fallas: escribe la fecha y responde s/n por cada estudiante.
8. Ver las fallas del curso.
9. Ver su horario de la semana.
10. Cambiar el aula y la descripción de un curso.
11. Cerrar sesión.

### Lo que puede hacer el estudiante

1. Ver sus cursos y cuántos créditos tiene inscritos.
2. Ver sus notas.
3. Ver sus promedios: el de cada curso, el del semestre y el acumulado.
4. Ver sus fallas.
5. Ver su horario.
6. Ver el plan de estudios, con cada materia marcada como aprobada, cursando, perdida, bloqueada o disponible.
7. Ver su historial.
8. Pedir una recomendación de materias.
9. Cerrar sesión.

Las notas van de 0.0 a 5.0 con un decimal (sirve `4.5` o `4,5`) y se pasa con 3.0. El promedio acumulado tiene en cuenta los créditos de cada materia; los demás son promedios normales.

Si el usuario escribe algo que no sirve (una letra donde va un número, una fecha que no existe, una nota de 7), el programa le dice qué esperaba y vuelve a preguntar.

### El recomendador

El estudiante escoge un enfoque (inteligencia artificial, ciberseguridad, matemáticas, ciencia de datos, desarrollo de software, computación científica o sistemas y redes) y cuánta carga quiere: baja (hasta 10 créditos), moderada (15) o alta (20). Estos límites son inventados, no son los de la UNAL.

Luego el programa:

1. Toma las materias que el estudiante no ha aprobado y no está viendo.
2. Deja solo las que tienen todos los prerrequisitos aprobados.
3. Pone primero las de su enfoque y después las demás, cada grupo ordenado por semestre.
4. Las va agregando mientras no se pase del límite de créditos.
5. Explica por qué recomienda cada una.

No usa inteligencia artificial: son reglas sencillas, parecidas a lo que haría uno revisando la malla a mano. Qué materia pertenece a qué enfoque lo decidimos nosotros.

### El cifrado César

Cada letra, número o vocal con tilde se cambia por la que está 7 puestos más adelante en el alfabeto. Al llegar al final se vuelve al principio. Los espacios y signos como `|` quedan igual. Para leer el archivo se hace lo mismo pero hacia atrás.

Es solo para mostrar la idea: no protege nada de verdad. Hay apenas 75 claves posibles y la clave está escrita en `config.py`.

### Los datos y el archivo

- La primera vez que se abre el programa se crea `datos_cifrados.txt` con los datos de ejemplo.
- Cada nota, falla o cambio se guarda en el momento.
- Para volver a los datos de ejemplo basta con borrar `datos_cifrados.txt`.
- Si el archivo está dañado, el programa dice en qué línea y se cierra sin tocarlo.

### Pruebas

`pruebas.py` revisa el cifrado, que los datos se guarden y se lean igual, los promedios, las validaciones, que un profesor no pueda tocar cursos ajenos y que el recomendador dé lo esperado. También revisa que el código no use diccionarios, `json`, `try` ni clases. Además probamos el programa a mano con todos los usuarios.

### Limitaciones

- Cualquiera que sepa un nombre de usuario puede entrar.
- No se pueden crear usuarios, materias ni cursos desde el programa.
- El cifrado César no es seguridad real.
- Si se presiona `Ctrl+C`, Python muestra su mensaje de interrupción, porque no usamos `try`.
- El programa no sabe la fecha de hoy, así que no revisa si la fecha de una falla es futura.
- Los prerrequisitos de las 3 materias optativas no aparecen en la malla oficial; los que usamos son inventados y el programa los marca como "pendiente de verificación".

## 4. Contribución de cada integrante

| Integrante | Qué hizo |
|------------|----------|
| Tomás Sandoval | Creó el repositorio y la primera versión: registro de usuarios con contraseña, materias con prerrequisitos, recomendación por créditos, armado de horario y registro de notas y asistencia. De su versión quedaron la idea del recomendador (materias disponibles según prerrequisitos y un límite de créditos), la escala de notas y el periodo 2026-2. |
| Daniel Ferrer | Rehízo el programa completo con los dos roles (profesor y estudiante), las 15 materias reales de la malla, el recomendador por enfoque y carga, el cifrado César, los datos de ejemplo y las pruebas automáticas. |
| [tu nombre] | Pulió la parte de consola y simplificó el código para que use solo lo visto en el curso: cambió los diccionarios por listas, el formato JSON por texto con `\|`, quitó `os`, `datetime` y `try`, acortó los comentarios y escribió este reporte. |

El historial de commits del repositorio debe coincidir con esta tabla.

## 5. Uso de IA

Usamos inteligencia artificial en el proyecto, como lo permite el enunciado:

- **Claude (Anthropic), en Claude Code.** Se usó para reescribir el código sin diccionarios ni `json`, quitar los módulos que no vimos en clase, acortar los comentarios, adaptar las pruebas y redactar este README. Revisamos todo el código y lo probamos antes de entregarlo.
- **[Daniel: completar].** La versión de Daniel traía una carpeta `.kiro`, que es de la herramienta Kiro. Falta confirmar si se usó y para qué.

## 6. Referencias

- Universidad Nacional de Colombia, Facultad de Ciencias. *Malla curricular de Ciencias de la Computación*, sede Bogotá (Acuerdo 487 de 2022). https://ciencias.bogota.unal.edu.co/wp-content/uploads/Malla-curricular-Ciencias-de-la-Computacion.pdf
- Departamento de Matemáticas, UNAL. *Programa del curso Introducción a las Ciencias de la Computación y a la Programación*, 2026-2.
- J. Gómez, A. Rodríguez, C. Cubides y C. Sierra. Diapositivas del curso: *Funciones en Python* (T05), *Cadenas en Python* (T10), *Listas en Python* (T12), *Tuplas en Python* (T13) y *Arreglos y Matrices* (T13).
- A. Rodríguez. *Proyecto Final ICCP — Enunciado* y *Guía de GitHub*, 2026.
- Anthropic. Claude (asistente de IA), usado a través de Claude Code, diciembre de 2026.
