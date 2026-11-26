# Aplicación móvil | Casos de prueba

> Extracto de la entrega final académica de Urban Scooter (TripleTen, 2026). Se conservan los estados registrados; no constituye una nueva ejecución. Se omiten los enlaces privados de Jira y las capturas incrustadas. Los IDs de defectos se mantienen como referencias internas.

**Fuente:** pestaña «Tarea 3 casos de prueba».

| ID | Nombre | Resultado | ID bug |
| --- | --- | --- | --- |
| 1 | Ausencia de notificación un minuto antes de la hora establecida (21:58) | APROBADO |  |
| 2 | Recepción de notificación cuando faltan 2 horas | NO APROBADO | [BUG- T3-001](../bug-reports/BUG-T3-001.pdf) |
| 3 | Ausencia de notificación un minuto después de la hora establecida (22:00) | APROBADO |  |
| 4 | Contenido de notificación de plazo de entrega | BLOQUEADO | [BUG- T3-001](../bug-reports/BUG-T3-001.pdf) |
| 5 | Navegación desde la notificación a Mis pedidos | BLOQUEADO | [BUG- T3-001](../bug-reports/BUG-T3-001.pdf) |
| 6 | Diseño visual de la notificación push | BLOQUEADO | [BUG- T3-001](../bug-reports/BUG-T3-001.pdf) |
| 7 | Aviso sin Internet en Inicio de sesión | NO APROBADO | BUG- T3-002 |
| 8 | Aviso sin Internet al presionar "Olvidé la contraseña" | NO APROBADO | BUG- T3-004 |
| 9 | Aviso sin conexión al presionar el botón "?". | NO APROBADO | BUG- T3-005 |
| 10 | Aviso sin Internet en Todos los pedidos | APROBADO |  |
| 11 | Aviso sin Internet en Mis pedidos | APROBADO |  |
| 12 | Aviso sin conexión al presionar el botón "Aceptar" en la ventana "Todos los pedidos" | APROBADO |  |
| 13 | Aviso sin conexión al presionar el botón "Completar". | APROBADO |  |
| 14 | Aviso sin conexión al presionar el filtro por estación. | NO APROBADO | BUG- T3-006 |
| 15 | Aviso sin conexión al presionar "Cerrar sesión". | NO APROBADO | BUG- T3-007 |
| 16 | Cerrar el aviso sin Internet con el botón indicado | APROBADO |  |
| 17 | El aviso sin Internet no se cierra tocando fuera | NO APROBADO | BUG- T3-003 |
| 18 | Reaparición del aviso mientras no hay conexión | APROBADO |  |
| 19 | Diseño visual del aviso Sin acceso a Internet | APROBADO |  |

## Caso 1 — Ausencia de notificación un minuto antes de la hora establecida (21:58)

**Precondiciones:** El repartidor ha iniciado sesión. Existe un pedido aceptado y pendiente de completar. La fecha de entrega corresponde a la fecha actual del dispositivo. El dispositivo tiene conexión a Internet y las notificaciones están habilitadas. La hora del dispositivo está configurada a las 9:57 p. m.

**Pasos:**

1. Acceder a la pestaña "Mis pedidos".
2. Mantener el pedido sin completar hasta las 21:58 del día de entrega.
3. Revisar las notificaciones del dispositivo.

**Resultado esperado:** No se recibe la notificación push de plazo de entrega a las 21:58.

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** APROBADO

## Caso 2 — Recepción de notificación cuando faltan 2 horas

**Precondiciones:** Sesión iniciada. Existe un pedido aceptado sin completar, cuya fecha de entrega es el día de prueba. Las notificaciones de la aplicación están permitidas y se puede observar el momento del aviso.

**Pasos:**

1. Preparar un pedido aceptado pendiente de completar para el día de prueba.
2. Mantener el pedido sin completar hasta las 21:59 de su fecha de entrega.
3. Revisar las notificaciones del dispositivo.

**Resultado esperado:** Se recibe una notificación push al faltar 2 horas para las 23:59 del día de entrega.

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** NO APROBADO · **ID bug:** [BUG- T3-001](../bug-reports/BUG-T3-001.pdf)

## Caso 3 — Ausencia de notificación un minuto después de la hora establecida (22:00)

**Precondiciones:** Sesión iniciada. Existe un pedido aceptado sin completar, cuya fecha de entrega corresponde a la fecha actual del dispositivo. Las notificaciones están permitidas. Existe conexión a Internet. La hora del dispositivo está configurada a las 21:59.

**Pasos:**

1. Acceder a la pestaña "Mis pedidos".
2. Mantener el pedido sin completar hasta las 22:00 del día de entrega.
3. Revisar las notificaciones del dispositivo.

**Resultado esperado:** No se recibe una nueva notificación push de plazo de entrega a las 22:00.

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** APROBADO

## Caso 4 — Contenido de notificación de plazo de entrega

**Precondiciones:** Se ha recibido una notificación push por un pedido aceptado que todavía no se ha completado.

**Pasos:**

1. Desplegar la notificación recibida.
2. Leer el título y el contenido de la notificación.

**Resultado esperado:** Se informa "2 horas hasta el final del pedido", se identifica el pedido/dirección y aparece la indicación de contactar a soporte: 0101 si no se llega a tiempo.

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** BLOQUEADO · **ID bug:** [BUG- T3-001](../bug-reports/BUG-T3-001.pdf)

## Caso 5 — Navegación desde la notificación a Mis pedidos

**Precondiciones:** La aplicación tiene un pedido aceptado y ha llegado su notificación de dos horas restantes.

**Pasos:**

1. Desplegar la notificación de Urban Scooter.
2. Tocar la notificación.
3. Comprobar qué pestaña muestra la aplicación.

**Resultado esperado:** Se abre la aplicación directamente en la pestaña "Mis pedidos".

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** BLOQUEADO · **ID bug:** [BUG- T3-001](../bug-reports/BUG-T3-001.pdf)

## Caso 6 — Diseño visual de la notificación push

**Precondiciones:** Hay una notificación push recibida y se dispone del diseño de referencia correspondiente en Figma.

**Pasos:**

1. Mostrar la notificación de dos horas restantes en el dispositivo.
2. Abrir el diseño correspondiente en Figma.
3. Comparar el contenido y la presentación de la notificación con el diseño aprobado.

**Resultado esperado:** El contenido y la presentación visual de la notificación coinciden con el diseño aprobado de Figma.

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** BLOQUEADO · **ID bug:** [BUG- T3-001](../bug-reports/BUG-T3-001.pdf)

## Caso 7 — Aviso sin Internet en Inicio de sesión

**Precondiciones:** Aplicación abierta en "Inicio de sesión". Existe un botón activo y se puede desactivar la conexión a Internet del emulador.

**Pasos:**

1. Abrir la pantalla "Inicio de sesión" y dejar activo el botón que se probará.
2. Desactivar el acceso a Internet del emulador.
3. Tocar el botón activo.

**Resultado esperado:** Aparece la ventana emergente con el título "Sin acceso a Internet".

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** NO APROBADO · **ID bug:** BUG- T3-002

## Caso 8 — Aviso sin Internet al presionar "Olvidé la contraseña"

**Precondiciones:** La aplicación está abierta en la pantalla de inicio de sesión. El dispositivo tiene conexión a Internet.

**Pasos:**

1. Desactivar la conexión a Internet del dispositivo.
2. Presionar el botón "Olvidé la contraseña".
3. Verificar la aparición de la ventana de aviso.

**Resultado esperado:** Aparece la ventana emergente con el título "Sin acceso a Internet".

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** NO APROBADO · **ID bug:** BUG- T3-004

## Caso 9 — Aviso sin conexión al presionar el botón "?".

**Precondiciones:** La aplicación está abierta en la pantalla de inicio de sesión. El dispositivo tiene conexión a Internet.

**Pasos:**

1. Desactivar la conexión Wi-Fi y los datos móviles del dispositivo.
2. Presionar el botón "?" ubicado en la parte inferior derecha de la pantalla.
3. Verificar la aparición de la ventana de aviso.

**Resultado esperado:** Aparece la ventana emergente con el título "Sin acceso a Internet".

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** NO APROBADO · **ID bug:** BUG- T3-005

## Caso 10 — Aviso sin Internet en Todos los pedidos

**Precondiciones:** Sesión iniciada y pantalla "Todos los pedidos" cargada, con al menos un botón activo.

**Pasos:**

1. Abrir la pestaña "Todos los pedidos" con conexión disponible.
2. Desactivar el acceso a Internet del emulador.
3. Tocar un botón activo de esa pantalla.

**Resultado esperado:** Aparece la ventana emergente "Sin acceso a Internet".

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** APROBADO

## Caso 11 — Aviso sin Internet en Mis pedidos

**Precondiciones:** Sesión iniciada, pestaña "Mis pedidos" cargada y un botón activo disponible (por ejemplo, "Completar" en un pedido aceptado).

**Pasos:**

1. Abrir la pestaña "Mis pedidos" con conexión disponible.
2. Desactivar el acceso a Internet del emulador.
3. Tocar un botón activo de esa pantalla.

**Resultado esperado:** Aparece la ventana emergente "Sin acceso a Internet".

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** APROBADO

## Caso 12 — Aviso sin conexión al presionar el botón "Aceptar" en la ventana "Todos los pedidos"

**Precondiciones:** Sesión iniciada. La aplicación está abierta en la pestaña "Todos los pedidos". Existe al menos un pedido disponible para aceptar. El dispositivo tiene conexión a Internet.

**Pasos:**

1. Desactivar la conexión Wi-Fi y los datos móviles del dispositivo.
2. Presionar el botón "Aceptar" de un pedido disponible.
3. Verificar la aparición de la ventana de aviso.

**Resultado esperado:** Aparece la ventana emergente "Sin acceso a Internet".

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** APROBADO

## Caso 13 — Aviso sin conexión al presionar el botón "Completar".

**Precondiciones:** Sesión iniciada. La aplicación está abierta en la pestaña "Mis pedidos". Existe al menos un pedido aceptado y pendiente de completar. El dispositivo tiene conexión a Internet.

**Pasos:**

1. Desactivar la conexión Wi-Fi y los datos móviles del dispositivo.
2. Presionar el botón "Completar" del pedido pendiente.
3. Verificar la aparición de la ventana de aviso.

**Resultado esperado:** Aparece la ventana emergente "Sin acceso a Internet".

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** APROBADO

## Caso 14 — Aviso sin conexión al presionar el filtro por estación.

**Precondiciones:** Sesión iniciada. La aplicación está abierta en la pestaña "Todos los pedidos". El dispositivo tiene conexión a Internet.

**Pasos:**

1. Desactivar la conexión Wi-Fi y los datos móviles del dispositivo.
2. Presionar el botón de filtro por estación de metro.
3. Verificar la aparición de la ventana de aviso.

**Resultado esperado:** Aparece la ventana emergente "Sin acceso a Internet".

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** NO APROBADO · **ID bug:** BUG- T3-006

## Caso 15 — Aviso sin conexión al presionar "Cerrar sesión".

**Precondiciones:** Sesión iniciada. La aplicación está abierta en la pantalla de lista de pedidos. El dispositivo tiene conexión a Internet.

**Pasos:**

1. Desactivar la conexión Wi-Fi y los datos móviles del dispositivo.
2. Presionar el botón "Cerrar sesión", identificado con el icono de usuario en la parte superior derecha.
3. Verificar la aparición de la ventana de aviso.

**Resultado esperado:** Aparece la ventana emergente "Sin acceso a Internet".

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** NO APROBADO · **ID bug:** BUG- T3-007

## Caso 16 — Cerrar el aviso sin Internet con el botón indicado

**Precondiciones:** Está visible la ventana emergente "Sin acceso a Internet".

**Pasos:**

1. Localizar el botón de la ventana (denominado "Aceptar" en el texto del requisito).
2. Tocar ese botón.
3. Observar la ventana emergente.

**Resultado esperado:** La ventana emergente se cierra al tocar el botón de confirmación.

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** APROBADO

## Caso 17 — El aviso sin Internet no se cierra tocando fuera

**Precondiciones:** Está visible la ventana emergente "Sin acceso a Internet" y la aplicación permanece sin conexión.

**Pasos:**

1. Tocar una zona fuera de la ventana emergente.
2. Comprobar si el aviso permanece visible.

**Resultado esperado:** La ventana "Sin acceso a Internet" permanece abierta; el requisito indica que solo se cierra mediante "Aceptar".

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** NO APROBADO · **ID bug:** BUG- T3-003

## Caso 18 — Reaparición del aviso mientras no hay conexión

**Precondiciones:** La aplicación permanece sin conexión a Internet y se muestra la ventana "Sin acceso a Internet".

**Pasos:**

1. Tocar el botón de confirmación para cerrar la ventana.
2. Mantener desactivada la conexión a Internet.
3. Tocar otra zona o botón activo de la aplicación.

**Resultado esperado:** Vuelve a mostrarse la ventana emergente "Sin acceso a Internet".

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** APROBADO

## Caso 19 — Diseño visual del aviso Sin acceso a Internet

**Precondiciones:** Se puede provocar la ventana sin conexión y se dispone del diseño correspondiente en Figma.

**Pasos:**

1. Desactivar la conexión del emulador y tocar un botón activo.
2. Mostrar la ventana emergente "Sin acceso a Internet".
3. Comparar la ventana con la referencia visual de Figma.

**Resultado esperado:** El diseño de la ventana emergente coincide con Figma, incluida la disposición de textos y el botón de confirmación.

**Entorno:** Android Studio Quail 3 | 2026.1.3
Google APIs Intel x86_64 Atom System Image | API 28 | Resolution 1080x1920 | Android 9.0

**Estado registrado:** APROBADO

[Volver al caso de estudio](../README.md)
