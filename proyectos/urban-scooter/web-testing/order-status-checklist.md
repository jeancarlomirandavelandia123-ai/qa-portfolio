# Estado del pedido | Lista de comprobación

> Extracto de la entrega final académica de Urban Scooter (TripleTen, 2026). Se conservan los estados registrados; no constituye una nueva ejecución. Se omiten los enlaces privados de Jira y las capturas incrustadas. Los IDs de defectos se mantienen como referencias internas.

**Fuente:** pestaña «Tarea 2 lista de comprobación».

| ID | Descripción de la revisión | Chrome 157 – 1920 × 1080 | Opera 140 – 1280 × 720 | ID del bug |
| --- | --- | --- | --- | --- |
| 1 | Botón «Sí»: Confirma el pedido y muestra su número. | NO APROBADO | APROBADO | [BUG-T2.2-001](../bug-reports/BUG-T2.2-001.pdf) |
| 2 | Botón «Estado del pedido»: Muestra el campo "Número de pedido". | APROBADO | APROBADO |  |
| 3 | Botón «Pedir»: Abre el formulario "Para quién es el scooter". | APROBADO | APROBADO |  |
| 4 | Campo "Número de pedido": Al introducir un número válido y pulsar Enter, muestra la información del pedido. | NO APROBADO | NO APROBADO | BUG-T2.2-002 |
| 5 | Número de pedido inexistente: Muestra "No existe tal pedido. ¿Seguro que ese es el número correcto?". | APROBADO | APROBADO |  |
| 6 | Consulta de otro pedido: Permite introducir otro número y consultar su estado. | APROBADO | APROBADO |  |
| 7 | Botón "Ver": Se muestra junto al campo de consulta, según el diseño. | APROBADO | APROBADO |  |
| 8 | Datos del pedido: Muestra la información registrada del pedido correspondiente. | APROBADO | APROBADO |  |
| 9 | Textos largos: Los datos que exceden una línea continúan en la siguiente. | NO APROBADO | NO APROBADO | BUG-T2.2-009 |
| 10 | Cadena de estados: Solo un estado puede permanecer activo a la vez. | APROBADO | APROBADO |  |
| 11 | Estado activo: Se muestra resaltado en negro. | APROBADO | APROBADO |  |
| 12 | Estados inactivos: Se muestran en gris. | APROBADO | APROBADO |  |
| 13 | Estados completados: El número del estado cambia por una marca de verificación. | APROBADO | APROBADO |  |
| 14 | Estado "El scooter está en el almacén": Se activa después de realizar el pedido. | APROBADO | APROBADO |  |
| 15 | Estado "El repartidor está en camino": Se activa cuando el repartidor acepta el pedido. | APROBADO | APROBADO |  |
| 16 | Nombre del repartidor: Aparece en el aviso del estado "En camino". | NO APROBADO | NO APROBADO | BUG-T2.2-003 |
| 17 | Nombre largo del repartidor: El aviso continúa en una segunda línea cuando es necesario. | NO APROBADO | NO APROBADO | BUG-T2.2-003 |
| 18 | Estado "El servicio de entrega llegó": Se activa cuando el repartidor pulsa "Completar". | NO APROBADO | NO APROBADO | BUG-T2.2-004 |
| 19 | Estado "Bien, vamos a dar un paseo": Se activa al confirmar la finalización de la entrega. | APROBADO | APROBADO |  |
| 20 | Fecha de finalización del alquiler: Muestra el texto "El alquiler finalizará el". | NO APROBADO | APROBADO | BUG-T2.2-005 |
| 21 | Cálculo del alquiler: La fecha de finalización considera la entrega efectiva y los días contratados. | NO APROBADO | APROBADO | BUG-T2.2-005 |
| 22 | Estado "El periodo de alquiler terminó": Se muestra al finalizar el alquiler, según la actualización del frontend. | BLOQUEADO | BLOQUEADO | BUG-T2.2-008 |
| 23 | Estado anterior al fin del alquiler: Conserva su texto y pasa a gris. | BLOQUEADO | BLOQUEADO | BUG-T2.2-008 |
| 24 | Cancelación disponible: El pedido puede cancelarse antes de que el repartidor lo recoja. | NO APROBADO | NO APROBADO | [BUG-T2.2-006](../bug-reports/BUG-T2.2-006.pdf) |
| 25 | Cancelación no disponible: El botón "Cancelar el pedido" no admite clics cuando el repartidor ya tiene el pedido. | NO APROBADO | NO APROBADO | BUG-T2.2-007 |
| 26 | Botón "Cancelar el pedido": Abre la ventana de confirmación. | APROBADO | APROBADO |  |
| 27 | Ventana de confirmación: Muestra "¿Deseas cancelar el pedido?" y los botones "Cancelar" y "Atrás". | APROBADO | APROBADO |  |
| 28 | Botón "Atrás": Regresa a la pantalla de estado sin cancelar el pedido. | APROBADO | APROBADO |  |
| 29 | Botón "Cancelar": Confirma la cancelación del pedido. | NO APROBADO | NO APROBADO | [BUG-T2.2-006](../bug-reports/BUG-T2.2-006.pdf) |
| 30 | Confirmación de cancelación: Muestra el mensaje de cancelación y el botón "Bien". | APROBADO | APROBADO |  |
| 31 | Botón "Bien": Regresa a la página de inicio. | APROBADO | APROBADO |  |
| 32 | Pedido cancelado: Se elimina del sistema y ya no puede consultarse. | NO APROBADO | NO APROBADO | [BUG-T2.2-006](../bug-reports/BUG-T2.2-006.pdf) |
| 33 | Pedido atrasado: Se identifica como atrasado si no se entrega antes de terminar la fecha programada. | APROBADO | APROBADO |  |
| 34 | Estado de retraso: Muestra "El repartidor o repartidora se demoró". | APROBADO | APROBADO |  |
| 35 | Aviso de retraso: Muestra el mensaje de demora y el número de soporte 0101 en rojo. | APROBADO | APROBADO |  |
| 36 | Alquiler entregado con retraso: El tiempo de alquiler comienza desde la entrega efectiva. | NO APROBADO | APROBADO | BUG-T2.2-005 |

[Volver al caso de estudio](../README.md)
