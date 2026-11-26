# Urban Scooter | QA integral: Web, Mobile y Back-end

**Contexto:** proyecto final académico del bootcamp de QA Engineer de TripleTen, 2026.

## Objetivo

Evaluar una aplicación de alquiler de scooters frente a sus requisitos funcionales y diseños, cubriendo la interfaz web, la aplicación móvil y los servicios de back-end. Identificar defectos, documentar su impacto y verificar los resultados de las pruebas.

## Mi contribución

- Analicé requisitos y diseños en Figma; elaboré un mapa mental del formulario de pedido y listas de comprobación.
- Diseñé pruebas de validación de campos mediante partición de equivalencia y análisis de valores límite.
- Ejecuté pruebas web en Chrome y Opera, incluyendo el formulario de pedido y el estado del pedido.
- Diseñé y ejecuté casos de prueba móviles mediante un emulador Android, incluyendo notificaciones y comportamiento sin conexión.
- Realicé pruebas API con Postman para funcionalidades de repartidores y pedidos, y verifiqué datos mediante consultas SQL en PostgreSQL.
- Documenté defectos con pasos de reproducción, resultados esperados y reales, y evidencias en Jira.

## Ejemplos de hallazgos

| Componente | Hallazgo observado | Resultado esperado |
| --- | --- | --- |
| Web | El formulario permitía avanzar con el campo de dirección vacío. | Impedir el avance cuando falta un campo obligatorio. |
| Mobile | El aviso sin conexión podía cerrarse al tocar fuera del botón OK. | Mantener el aviso hasta realizar la acción indicada por los requisitos. |
| Mobile | No se recibió la notificación de entrega en el momento especificado durante la prueba. | Recibir la notificación en el momento establecido. |

Los hallazgos describen observaciones del entorno de pruebas académico; no son incidentes de un sistema productivo.

## Resultados y entregables

La siguiente tabla recoge los estados de la entrega final de las tareas 2, 3 y 4. En web, cada revisión o condición tiene un resultado por navegador; no se trata de casos únicos adicionales.

| Componente / entregable | Unidad | Total | Aprobado | No aprobado | Bloqueado |
| --- | --- | --- | --- | --- | --- |
| Estado del pedido – Chrome | Revisión | 36 | 21 | 13 | 2 |
| Estado del pedido – Opera | Revisión | 36 | 25 | 9 | 2 |
| Validación de datos – Chrome | Condición | 71 | 46 | 25 | 0 |
| Validación de datos – Opera | Condición | 71 | 46 | 25 | 0 |
| Mobile | Caso de prueba | 19 | 9 | 7 | 3 |
| API / Back-end | Revisión | 44 | 23 | 21 | 0 |

Los resultados no aprobados corresponden a verificaciones que no satisficieron el resultado esperado registrado; los bloqueados no pudieron completarse. Las cifras cuentan verificaciones, no defectos únicos. El proyecto incluye también un mapa mental y reportes de defectos en Jira.

## Herramientas

Postman, SQL, PostgreSQL, Jira, Figma, draw.io, Android Studio, Chrome DevTools, Chrome y Opera.

## Evidencias

Extractos de los entregables originales en Markdown, con los estados registrados en la entrega final:

- [Web: lista de comprobación del estado del pedido](web-testing/order-status-checklist.md)
- [Web: validación de datos del formulario](web-testing/data-validation.md)
- [Mobile: casos de prueba](mobile-testing/mobile-test-cases.md)
- [Back-end: lista de comprobación API](api-testing/api-checklist.md)

### Mapa mental del formulario de pedido

Artefacto elaborado en draw.io para organizar el análisis de los requisitos del formulario de pedido de Urban Scooter en dos ramas principales: funcionalidad e interfaz. Sirvió como apoyo para identificar los elementos que debían revisarse durante el diseño de pruebas web.

- [Ver mapa mental (PNG)](web-testing/order-form-mind-map.png): vista general del artefacto.
- [Descargar mapa mental editable (.drawio)](web-testing/order-form-mind-map.drawio): archivo original para abrir en [diagrams.net](https://app.diagrams.net/) y ampliar o consultar sus detalles.

### Informes de errores

- [Consultar los cuatro informes de errores (PDF)](bug-reports/README.md): ejemplos de Web, Mobile y API, con evidencias y trazabilidad a los entregables.

Se omiten enlaces privados a Jira, capturas incrustadas de las tablas y enlaces al servidor temporal. Los informes seleccionados se presentan en versión pública con datos de identificación ocultos cuando corresponde.

[Volver al portafolio](../../README.md)
