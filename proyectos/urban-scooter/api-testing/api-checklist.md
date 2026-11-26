# Back-end | Lista de comprobación API

> Extracto de la entrega final académica de Urban Scooter (TripleTen, 2026). Se conservan los estados registrados; no constituye una nueva ejecución. Se omiten los enlaces privados de Jira y las capturas incrustadas. Los IDs de defectos se mantienen como referencias internas.

**Fuente:** pestaña «Tarea 4 lista de comprobación». La columna «Fila» corresponde a la fila original. Las descripciones expresan la revisión o el resultado esperado; el estado no permite deducir por sí solo el resultado real exacto.

## Crear un repartidor o repartidora: POST /api/v1/courier

### Solicitud válida

| Fila | Descripción de la revisión | Estado | ID bug |
| --- | --- | --- | --- |
| 3 | Registro con login y firstName de 2 letras latinas y contraseña de 4 dígitos: 201 Created, {"ok": true}. | APROBADO |  |
| 4 | Registro con login y firstName de 10 letras latinas y contraseña de 4 dígitos: 201 Created, {"ok": true}. | APROBADO |  |
| 5 | Registro con login y firstName de 5 letras latinas y contraseña de 4 dígitos: 201 Created, {"ok": true}. | APROBADO |  |
| 6 | Registro sin firstName (campo opcional), con login y contraseña válidos: 201 Created, {"ok": true}. | APROBADO |  |
| 7 | Registro válido: 201 Created, {"ok": true}. Los valores de login y firstName se almacenan correctamente en la tabla Couriers. | APROBADO |  |
| 8 | Registro válido: 201 Created, {"ok": true}. El campo passwordHash de Couriers almacena el hash de la contraseña y no la contraseña original. | APROBADO |  |
| 9 | Registrar un repartidor: 201 Created, {"ok": true}. Autorizarlo con sus credenciales: 200 OK, se devuelve el ID del repartidor, comprobando la correspondencia entre la contraseña y su hash. | APROBADO |  |
| 10 | Contraseña de exactamente 4 dígitos enteros: 201 Created, {"ok": true}. | APROBADO |  |
| 11 | Registro con login de 3 letras latinas, firstName válido y contraseña de 4 dígitos: 201 Created, {"ok": true} | APROBADO |  |
| 12 | Registro con login de 9 letras latinas, firstName válido y contraseña de 4 dígitos: 201 Created, {"ok": true}. | APROBADO |  |

### Solicitud no válida

| Fila | Descripción de la revisión | Estado | ID bug |
| --- | --- | --- | --- |
| 14 | Registrar un segundo repartidor con un login existente: 409 Conflict, {"message": "Este inicio de sesión no está disponible"}. | APROBADO |  |
| 15 | Login con 1 letra latina: 400 Bad Request, se rechaza por longitud inferior a 2 caracteres. | NO APROBADO | BUG- T4-001 |
| 16 | Login con 11 letras latinas: 400 Bad Request, se rechaza por longitud superior a 10 caracteres. | NO APROBADO | BUG- T4-002 |
| 17 | Login que contiene números: 400 Bad Request, se rechaza por admitir solo letras latinas. | NO APROBADO | BUG- T4-003 |
| 18 | Login que contiene símbolos o signos de puntuación: 400 Bad Request, se rechaza por admitir solo letras latinas. | NO APROBADO | BUG- T4-004 |
| 19 | Login que contiene espacios: 400 Bad Request, se rechaza por admitir solo letras latinas. | NO APROBADO | BUG- T4-005 |
| 20 | Login con letras de un alfabeto no latino: 400 Bad Request, se rechaza el registro. | NO APROBADO | BUG- T4-006 |
| 21 | Login vacío: 400 Bad Request, {"message": "No hay suficientes datos para crear una cuenta"}. | APROBADO |  |
| 22 | Solicitud sin login: 400 Bad Request, {"message": "No hay suficientes datos para crear una cuenta"}. | APROBADO |  |
| 23 | firstName con 1 letra latina: 400 Bad Request, se rechaza por longitud inferior a 2 caracteres. | NO APROBADO | BUG- T4-007 |
| 24 | firstName con 11 letras latinas: 400 Bad Request, se rechaza por longitud superior a 10 caracteres. | NO APROBADO | BUG- T4-008 |
| 25 | firstName con números: 400 Bad Request, se rechaza por admitir solo letras latinas. | NO APROBADO | BUG- T4-009 |
| 26 | firstName con símbolos o signos de puntuación: 400 Bad Request, se rechaza por admitir solo letras latinas. | NO APROBADO | BUG- T4-010 |
| 27 | firstName con letras de un alfabeto no latino: 400 Bad Request, se rechaza el registro. | NO APROBADO | BUG- T4-011 |
| 28 | firstName enviado como cadena vacía: 400 Bad Request, se rechaza por longitud inferior a 2 caracteres. | NO APROBADO | BUG- T4-012 |
| 29 | Contraseña de 3 dígitos: 400 Bad Request, se rechaza por longitud inferior a 4 caracteres. | NO APROBADO | BUG- T4-013 |
| 30 | Contraseña de 5 dígitos: 400 Bad Request, se rechaza por longitud superior a 4 caracteres. | NO APROBADO | BUG- T4-014 |
| 31 | Contraseña que contiene letras: 400 Bad Request, se rechaza por admitir solo números enteros. | NO APROBADO | BUG- T4-015 |
| 32 | Contraseña que contiene símbolos: 400 Bad Request, se rechaza por admitir solo números enteros. | NO APROBADO | BUG- T4-016 |
| 33 | Contraseña con valor decimal: 400 Bad Request, se rechaza por admitir solo números enteros. | NO APROBADO | BUG- T4-017 |
| 34 | Contraseña vacía: 400 Bad Request, {"message": "No hay suficientes datos para crear una cuenta"}. | APROBADO |  |
| 35 | Solicitud sin contraseña: 400 Bad Request, {"message": "No hay suficientes datos para crear una cuenta"}. | APROBADO |  |

## Eliminar repartidor: DELETE /api/v1/courier/:id

### Solicitud válida

| Fila | Descripción de la revisión | Estado | ID bug |
| --- | --- | --- | --- |
| 37 | Eliminar un repartidor existente mediante su ID: 200 OK, {"ok": true}. La cuenta queda eliminada de Couriers. | APROBADO |  |
| 38 | Eliminar un repartidor con pedidos vinculados: 200 OK, {"ok": true}. Se eliminan el repartidor de Couriers y sus pedidos asociados de Orders. | NO APROBADO | BUG- T4-018 |

### Solicitud no válida

| Fila | Descripción de la revisión | Estado | ID bug |
| --- | --- | --- | --- |
| 40 | Eliminar un repartidor con ID inexistente: 404 Not Found, {"message": "No hay un mensajero con esta ID"}. | APROBADO |  |
| 41 | Eliminar un repartidor sin proporcionar ID: 400 Bad Request, {"message": "No hay datos suficientes para eliminar el mensajero"}. | NO APROBADO | BUG- T4-020 |

## Obtener pedido por seguimiento: GET /api/v1/orders/track

### Solicitud válida

| Fila | Descripción de la revisión | Estado | ID bug |
| --- | --- | --- | --- |
| 43 | Consultar un pedido mediante un número de seguimiento existente: 200 OK, se devuelve el objeto order con los datos correspondientes al pedido. | APROBADO |  |

### Solicitud no válida

| Fila | Descripción de la revisión | Estado | ID bug |
| --- | --- | --- | --- |
| 45 | Consultar un número de seguimiento inexistente: 404 Not Found, {"message": "Pedido no encontrado"}. | APROBADO |  |
| 46 | Consultar un pedido con un número de seguimiento no numérico: 400 Bad Request, se rechaza la solicitud por incumplir el tipo de dato requerido. | NO APROBADO | BUG- T4-019 |
| 47 | Consultar un pedido sin proporcionar el parámetro t: 400 Bad Request, {"message": "No hay suficientes datos para la búsqueda"}. | APROBADO |  |

## Cancelar pedido: PUT /api/v1/orders/cancel

### Solicitud válida

| Fila | Descripción de la revisión | Estado | ID bug |
| --- | --- | --- | --- |
| 49 | Cancelar un pedido existente que no ha sido aceptado por un repartidor: 200 OK, {"ok": true}. | APROBADO |  |

### Solicitud no válida

| Fila | Descripción de la revisión | Estado | ID bug |
| --- | --- | --- | --- |
| 51 | Cancelar un pedido sin proporcionar track: 400 Bad Request, {"message": "No hay suficientes datos para la búsqueda"}. | APROBADO |  |
| 52 | Cancelar un pedido con track inexistente: 404 Not Found, {"message": "Pedido no encontrado"}. | APROBADO |  |
| 53 | Cancelar un pedido aceptado por un repartidor: 409 Conflict, {"message": "El pedido se está procesando"}. | NO APROBADO | [BUG- T4-021](../bug-reports/BUG-T4-021.pdf) |

[Volver al caso de estudio](../README.md)
