# Hacer pedido | Validación de datos

> Extracto de la entrega final académica de Urban Scooter (TripleTen, 2026). Se conservan los estados registrados; no constituye una nueva ejecución. Se omiten los enlaces privados de Jira y las capturas incrustadas. Los IDs de defectos se mantienen como referencias internas.

**Fuente:** pestaña «Tarea 2 validación de datos». La columna «Fila» corresponde a la fila original del archivo. Las clases se agrupan por campo; los datos de prueba se conservan tal como se registraron.

## Nombre

| Fila | Clase | Límites | Datos dentro de la clase | Datos en los límites | Explicación | Chrome | Opera | ID bug |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | Longitud válida: de 2 a 15 caracteres | 2, 15 | Alejandra | Al(2), Ana(3), Aaaaaaaaaaaaaa(14), Aaaaaaaaaaaaaaa(15) | Comprobar que el campo acepta nombres de entre 2 y 15 caracteres con caracteres permitidos. | APROBADO | APROBADO |  |
| 3 | Longitud inferior a 2 caracteres |  | A |  | Comprobar que el campo no acepta nombres inferiores a 2 caracteres. El campo se resalte en rojo. El mensaje de error es "Introduce un nombre correcto". | APROBADO | APROBADO |  |
| 4 | Longitud superior a 15 caracteres |  | Aaaaaaaaaaaaaaaa |  | Comprobar que el campo no acepta nombres superiores a 15 caracteres. El campo se resalte en rojo. El mensaje de error es "Introduce un nombre correcto". | APROBADO | APROBADO |  |
| 5 | Caracteres permitidos (guiones) |  | Ana-Maria |  | Comprobar que el campo acepta nombres con guiones. | APROBADO | APROBADO |  |
| 6 | Caracteres permitidos (Espacios) |  | Ana Maria |  | Comprobar que el campo acepta nombres con espacios. | APROBADO | APROBADO |  |
| 7 | Caracteres no permitidos (números) |  | Ana123 |  | Comprobar que el campo no acepta nombres que contengan números. El campo se resalte en rojo. El mensaje de error es "Introduce un nombre correcto". | APROBADO | APROBADO |  |
| 8 | Campo obligatorio sin completar |  | Vacío (sin introducir caracteres) |  | Comprobar que no se pueda avanzar al siguiente formulario hasta que se rellene el campo de forma correcta. Cuando corresponda mostrar el error del campo, el mensaje esperado es "Introduce un nombre correcto". | APROBADO | APROBADO |  |
| 9 | Caracteres no permitidos (símbolos especiales) |  | Ana@Maria |  | Comprobar que el campo rechaza símbolos especiales. El campo se resalte en rojo. El mensaje de error es "Introduce un nombre correcto". | APROBADO | APROBADO |  |
| 10 | Caracteres no permitidos (alfabeto no latino) |  | Алексей |  | Comprobar que el campo rechaza letras de alfabetos no latinos. El campo se resalte en rojo. El mensaje de error es "Introduce un nombre correcto". | APROBADO | APROBADO |  |

## Apellido

| Fila | Clase | Límites | Datos dentro de la clase | Datos en los límites | Explicación | Chrome | Opera | ID bug |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11 | Longitud válida: de 2 a 15 caracteres | 2, 15 | Alejandra | Al(2), Ana(3), Aaaaaaaaaaaaaa(14), Aaaaaaaaaaaaaaa(15) | Comprobar que el campo acepta apellidos de entre 2 y 15 caracteres con caracteres permitidos. | APROBADO | APROBADO |  |
| 12 | Longitud inferior a 2 caracteres |  | A |  | Comprobar que el campo no acepta apellidos inferiores a 2 caracteres. El campo se resalte en rojo. El mensaje de error es "Introduce un apellido válido". | NO APROBADO | NO APROBADO | BUG- T2.3-001 |
| 13 | Longitud superior a 15 caracteres |  | Aaaaaaaaaaaaaaaa |  | Comprobar que el campo no acepta apellidos superiores a 15 caracteres. El campo se resalte en rojo. El mensaje de error es "Introduce un apellido válido". | NO APROBADO | NO APROBADO | BUG- T2.3-002  |
| 14 | Caracteres permitidos (guiones) |  | Ana-Maria |  | Comprobar que el campo acepta apellidos con guiones. | APROBADO | APROBADO |  |
| 15 | Caracteres permitidos (Espacios) |  | Ana Maria |  | Comprobar que el campo acepta apellidos con espacios. | APROBADO | APROBADO |  |
| 16 | Caracteres no permitidos (números) |  | Ana123 |  | Comprobar que el campo no acepta apellidos que contengan números. El campo se resalte en rojo. El mensaje de error es "Introduce un apellido válido". | NO APROBADO | NO APROBADO | BUG- T2.3-001 |
| 17 | Campo obligatorio sin completar |  | Vacío (sin introducir caracteres) |  | Comprobar que no se pueda avanzar al siguiente formulario hasta que se rellene el campo de forma correcta. Cuando corresponda mostrar el error del campo, el mensaje esperado es "Introduce un apellido válido". | NO APROBADO | NO APROBADO | BUG- T2.3-001 |
| 18 | Caracteres no permitidos (símbolos especiales) |  | Ana@Maria |  | Comprobar que el campo rechaza símbolos especiales. El campo se resalte en rojo. El mensaje de error es "Introduce un apellido válido". | NO APROBADO | NO APROBADO | BUG- T2.3-001 |
| 19 | Caracteres no permitidos (alfabeto no latino) |  | Алексей |  | Comprobar que el campo rechaza letras de alfabetos no latinos. El campo se resalte en rojo. El mensaje de error es "Introduce un apellido válido". | NO APROBADO | NO APROBADO | BUG- T2.3-001 |

## Dirección

| Fila | Clase | Límites | Datos dentro de la clase | Datos en los límites | Explicación | Chrome | Opera | ID bug |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20 | Longitud válida: de 5 a 50 caracteres | 5, 50 | Calle 10, Piso 2 | Valores de 5 caracteres (Casa1), <br>6 caracteres (Casa 1), <br>49caracteres (AbcdefghijAbcdefghijAbcdefghijAbcdefghijAbcdefghi), <br>50 caracteres (AbcdefghijAbcdefghijAbcdefghijAbcdefghijAbcdefghij) | Comprobar que el campo acepte una direccion entre 5 y 50caracteres con caracteres permitidos. | NO APROBADO | NO APROBADO | BUG- T2.3-003 |
| 21 | Longitud inferior a 5 caracteres |  | Casa |  | Comprobar que el campo no acepta direcciones inferiores a 5 caracteres. El campo se resalte en rojo. El mensaje de error es "Introduce una dirección válida". | NO APROBADO | NO APROBADO | BUG- T2.3-004 |
| 22 | Longitud superior a 50 caracteres |  | AbcdefghijAbcdefghijAbcdefghijAbcdefghijAbcdefghijA | Cadena de 51 caracteres (AbcdefghijAbcdefghijAbcdefghijAbcdefghijAbcdefghijA) | Comprobar que el campo no acepta direcciones superiores a 50 caracteres. El campo se resalte en rojo. El mensaje de error es "Introduce una dirección válida". | NO APROBADO | NO APROBADO | BUG- T2.3-004 |
| 23 | Caracteres permitidos (números) |  | Calle 123 |  | Comprobar que el campo acepta direcciones que contienen números. | APROBADO | APROBADO |  |
| 24 | Caracteres permitidos (guiones) |  | Calle-12 |  | Comprobar que el campo acepta direcciones que contienen guiones. | APROBADO | APROBADO |  |
| 25 | Caracteres permitidos (puntos) |  | Calle 12. Piso 3 |  | Comprobar que el campo acepta direcciones que contienen puntos. | APROBADO | APROBADO |  |
| 26 | Caracteres permitidos (comas) |  | Calle 12, Piso 3 |  | Comprobar que el campo acepta direcciones que contienen comas. | APROBADO | APROBADO |  |
| 27 | Caracteres permitidos (espacios) |  | Calle 12 Piso 3 |  | Comprobar que el campo acepta direcciones que contienen espacios entre palabras. | APROBADO | APROBADO |  |
| 28 | Caracteres no permitidos (símbolos especiales) |  | Calle @ 10 |  | Comprobar que el campo rechaza direcciones que contienen símbolos especiales no permitidos. El campo se resalta en rojo. El mensaje de error es "Introduce una dirección válida". | NO APROBADO | NO APROBADO | BUG- T2.3-004 |
| 29 | Caracteres no permitidos (alfabeto no latino) |  | Улица 12 |  | Comprobar que el campo rechaza direcciones que contienen letras de alfabetos no latinos. El campo se resalta en rojo. El mensaje de error es "Introduce una dirección válida". | NO APROBADO | NO APROBADO | BUG- T2.3-004 |
| 30 | Campo obligatorio sin completar |  | Vacío (sin introducir caracteres) |  | Comprobar que no se puede avanzar al siguiente formulario mientras el campo Dirección esté vacío. Cuando corresponda mostrar el error, el campo se resalta en rojo y aparece el mensaje "Introduce una dirección válida". | NO APROBADO | NO APROBADO | BUG- T2.3-014 |
| 31 | Espacios al inicio de la dirección |  | ( Calle 12) |  | Comprobar que el campo elimina los espacios al inicio de la dirección cuando pierde el foco. El valor resultante debe ser "Calle 12". | APROBADO | APROBADO |  |
| 32 | Espacios al final de la dirección |  | (Calle 12  ) |  | Comprobar que el campo elimina los espacios al final de la dirección cuando pierde el foco. El valor resultante debe ser "Calle 12". | APROBADO | APROBADO |  |
| 33 | Espacios al inicio y al final |  | ( Calle 12 ) |  | Comprobar que el campo elimina los espacios al inicio y al final de la dirección cuando pierde el foco. El valor resultante debe ser "Calle 12". | APROBADO | APROBADO |  |

## Estación de metro

| Fila | Clase | Límites | Datos dentro de la clase | Datos en los límites | Explicación | Chrome | Opera | ID bug |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 34 | Estación válida |  | 1st Street |  | Comprobar que el campo permite seleccionar una estación de metro existente en la lista de sugerencias y que el valor seleccionado se muestra correctamente. | APROBADO | APROBADO |  |
| 35 | Estación inexistente |  | EstacionInventada123 |  | Comprobar que el campo no acepta una estación que no pertenece a la lista de estaciones de metro de Los Ángeles y que no permite avanzar con un valor inválido. | APROBADO | APROBADO |  |
| 36 | Campo obligatorio sin completar |  | Vacío (sin seleccionar estación) |  | Comprobar que no se puede avanzar al siguiente formulario cuando el campo Estación de metro está vacío, ya que es obligatorio. | APROBADO | APROBADO |  |
| 37 | Sugerencias de estaciones |  | Introducir el inicio del nombre de una estación existente (1st) |  | Comprobar que el campo muestra sugerencias de estaciones de metro procedentes de la lista almacenada en el backend. | APROBADO | APROBADO |  |

## Teléfono

| Fila | Clase | Límites | Datos dentro de la clase | Datos en los límites | Explicación | Chrome | Opera | ID bug |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 38 | Longitud válida de 10 a 12 caracteres | 46307.0 | +123456789 | +123456789(10), +1234567891(11), +12345678912(12) | Comprobar que el campo acepta números de teléfono de entre 10 y 12 caracteres que contengan únicamente caracteres permitidos. | NO APROBADO | NO APROBADO | BUG- T2.3-005 |
| 39 | Longitud inferior a 10 caracteres |  | +12345678 |  | Comprobar que el campo rechaza números de teléfono inferiores a 10 caracteres. El campo se resalta en rojo y muestra el mensaje "Introduce un número de teléfono válido". | NO APROBADO | NO APROBADO | BUG- T2.3-006 |
| 40 | Longitud superior a 12 caracteres |  | +123456789123 |  | Comprobar que el campo rechaza números de teléfono superiores a 12 caracteres. El campo se resalta en rojo y muestra el mensaje "Introduce un número de teléfono válido". | NO APROBADO | NO APROBADO | BUG- T2.3-007 |
| 41 | Caracteres permitidos (símbolo +) |  | +1234567891 |  | Comprobar que el campo acepta números de teléfono que contienen el símbolo "+" y cumplen con la longitud permitida. | APROBADO | APROBADO |  |
| 42 | Caracteres no permitidos (letras) |  | +1234A67891 |  | Comprobar que el campo rechaza números de teléfono que contienen letras. El campo se resalta en rojo y muestra el mensaje "Introduce un número de teléfono válido". | NO APROBADO | NO APROBADO | BUG- T2.3-006 |
| 43 | Caracteres no permitidos (espacios) |  | +1234 67891 |  | Comprobar que el campo rechaza números de teléfono que contienen espacios. El campo se resalta en rojo y muestra el mensaje "Introduce un número de teléfono válido". | NO APROBADO | NO APROBADO | BUG- T2.3-006 |
| 44 | Caracteres no permitidos (símbolos especiales) |  | +1234-67891 |  | Comprobar que el campo rechaza números de teléfono que contienen símbolos especiales diferentes de "+". El campo se resalta en rojo y muestra el mensaje "Introduce un número de teléfono válido". | NO APROBADO | NO APROBADO | BUG- T2.3-006 |
| 45 | Campo obligatorio sin completar |  | Vacío (sin introducir caracteres) |  | Comprobar que no se puede avanzar al siguiente formulario mientras el campo Teléfono esté vacío. Cuando corresponda mostrar el error, el campo se resalta en rojo y aparece el mensaje "Introduce un número de teléfono válido". | NO APROBADO | NO APROBADO | BUG- T2.3-006 |

## Fecha de entrega

| Fila | Clase | Límites | Datos dentro de la clase | Datos en los límites | Explicación | Chrome | Opera | ID bug |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 46 | Fecha válida (día siguiente) | Mañana | Seleccionar la fecha de mañana | Por ejemplo: 20/11/2026 | Comprobar que el calendario permite seleccionar la fecha del día siguiente al actual y que la fecha seleccionada aparece inmediatamente en el campo. | APROBADO | APROBADO |  |
| 47 | Fecha válida (posterior al día siguiente) |  | Seleccionar una fecha futura posterior a mañana | Por ejemplo: 21/11/2026 | Comprobar que el calendario permite seleccionar una fecha futura posterior al día siguiente y que el valor seleccionado aparece correctamente en el campo. | APROBADO | APROBADO |  |
| 48 | Fecha no permitida (día actual) | Hoy | Intentar seleccionar la fecha actual | Por ejemplo: 19/11/2026 | Comprobar que el calendario no permite seleccionar la fecha actual, ya que las entregas solo pueden programarse a partir del día siguiente. | NO APROBADO | NO APROBADO | BUG- T2.3-008 |
| 49 | Fecha no permitida (fecha pasada) | Ayer | Intentar seleccionar la fecha de ayer | Por ejemplo: 18/11/2026 | Comprobar que el calendario no permite seleccionar fechas anteriores al día actual. | NO APROBADO | NO APROBADO | BUG- T2.3-009 |
| 50 | Campo obligatorio sin completar |  | Vacío (sin seleccionar fecha) |  | Comprobar que no se puede realizar el pedido si el campo Fecha de entrega está vacío, ya que es obligatorio. | APROBADO | APROBADO |  |
| 51 | Introducción manual no permitida |  | 20/11/2026 (introducción manual) |  | Comprobar que el campo no permite introducir fechas manualmente y que la selección debe realizarse mediante el calendario desplegable. | NO APROBADO | NO APROBADO | BUG- T2.3-010 |
| 52 | Cambio de fecha seleccionada |  | Seleccionar mañana y después otra fecha futura (20/11/2026 → 25/11/2026) |  | Comprobar que el usuario puede seleccionar una fecha diferente y que el campo se actualiza inmediatamente con la nueva fecha seleccionada. | APROBADO | APROBADO |  |
| 53 | Apertura del calendario |  | Hacer clic en el campo Fecha de entrega |  | Comprobar que al hacer clic en el campo Fecha de entrega se abre el calendario desplegable y se muestra inicialmente el mes actual. | APROBADO | APROBADO |  |
| 54 | Resaltado azul del campo |  | Seleccionar una fecha válida y observar el diseño (20/11/2026) |  | Comprobar que el campo Fecha de entrega presenta el resaltado azul especificado en los requisitos y coincide con el diseño. | APROBADO | APROBADO |  |

## Periodo de alquiler

| Fila | Clase | Límites | Datos dentro de la clase | Datos en los límites | Explicación | Chrome | Opera | ID bug |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 55 | Periodo válido: de 1 a 7 días | 46029.0 | Seleccionar 4 día | 1 día, 2 días, 6 días, 7 días | Comprobar que la lista desplegable permite seleccionar periodos de alquiler de 1 a 7 días y muestra correctamente el periodo seleccionado. | APROBADO | APROBADO |  |
| 56 | Periodo inferior a 1 día |  | Comprobar que exista la opción de 0 días | 0 días | Comprobar que la lista desplegable no ofrece la opción de 0 días, ya que el periodo mínimo permitido es de 1 día. | APROBADO | APROBADO |  |
| 57 | Periodo superior a 7 días |  | Comprobar que exista la opción de 8 días | 8 días | Comprobar que la lista desplegable no ofrece la opción de 8 días ni periodos superiores, ya que el máximo permitido es de 7 días. | APROBADO | APROBADO |  |
| 58 | Campo obligatorio sin completar |  | Vacío (sin seleccionar periodo) |  | Comprobar que no se puede realizar el pedido si el campo "Periodo de alquiler" no tiene un valor seleccionado, ya que es obligatorio. | APROBADO | APROBADO |  |

## Color

| Fila | Clase | Límites | Datos dentro de la clase | Datos en los límites | Explicación | Chrome | Opera | ID bug |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 59 | Color opcional sin seleccionar |  | No seleccionar ningún color |  | Comprobar que el formulario permite realizar un pedido sin seleccionar ningún color, siempre que todos los campos obligatorios estén completados correctamente. | APROBADO | APROBADO |  |
| 60 | Selección individual (negro) |  | Seleccionar únicamente negro |  | Comprobar que el usuario puede seleccionar únicamente el color negro y que la casilla correspondiente queda marcada. | APROBADO | APROBADO |  |
| 61 | Selección individual (gris) |  | Seleccionar únicamente gris |  | Comprobar que el usuario puede seleccionar únicamente el color gris y que la casilla correspondiente queda marcada. | APROBADO | APROBADO |  |
| 62 | Selección simultánea (negro y gris) |  | Seleccionar negro y gris |  | Comprobar que el usuario puede seleccionar los colores negro y gris simultáneamente y que ambas casillas permanecen marcadas. | APROBADO | APROBADO |  |

## Comentario

| Fila | Clase | Límites | Datos dentro de la clase | Datos en los límites | Explicación | Chrome | Opera | ID bug |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 63 | Campo opcional sin completar |  | Vacío (sin introducir comentario) |  | Comprobar que el formulario permite realizar un pedido sin introducir un comentario, siempre que los campos obligatorios estén completados correctamente. | APROBADO | APROBADO |  |
| 64 | Longitud válida: máximo 24 caracteres | 24.0 | Dejar en porteria | ABCDEFGHIJKLMNOPQRSTUVW, ABCDEFGHIJKLMNOPQRSTUVWX | Comprobar que el campo acepta comentarios de hasta 24 caracteres que contengan únicamente caracteres permitidos. | APROBADO | APROBADO |  |
| 65 | Longitud superior a 24 caracteres |  | ABCDEFGHIJKLMNOPQRSTUVWXY |  | Comprobar que el campo no acepta comentarios superiores a 24 caracteres, ya que exceden la longitud máxima permitida. | NO APROBADO | NO APROBADO | BUG- T2.3-011 |
| 66 | Caracteres permitidos (números) |  | Dejar en piso 2 |  | Comprobar que el campo acepta comentarios que contienen números. | APROBADO | APROBADO |  |
| 67 | Caracteres permitidos (espacios) |  | Dejar en porteria |  | Comprobar que el campo acepta comentarios que contienen espacios entre palabras. | APROBADO | APROBADO |  |
| 68 | Caracteres permitidos (guiones) |  | Porteria-2 |  | Comprobar que el campo acepta comentarios que contienen guiones. | APROBADO | APROBADO |  |
| 69 | Caracteres permitidos (puntos) |  | Dejar en piso 2. |  | Comprobar que el campo acepta comentarios que contienen puntos. | APROBADO | APROBADO |  |
| 70 | Caracteres permitidos (comas) |  | Porteria, piso 2 |  | Comprobar que el campo acepta comentarios que contienen comas. | APROBADO | APROBADO |  |
| 71 | Caracteres no permitidos (símbolos especiales) |  | Puerta @ 2 |  | Comprobar que el campo no acepta comentarios que contienen símbolos especiales distintos de los caracteres permitidos. | NO APROBADO | NO APROBADO | BUG- T2.3-012 |
| 72 | Caracteres no permitidos (alfabeto no latino) |  | Дверь 12 |  | Comprobar que el campo no acepta comentarios que contienen letras de alfabetos no latinos. | NO APROBADO | NO APROBADO | BUG- T2.3-013 |

[Volver al caso de estudio](../README.md)
