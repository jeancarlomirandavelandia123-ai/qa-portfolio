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

- Proyecto final aprobado tras revisión académica.
- Mapa mental del formulario de pedido.
- Lista de comprobación de estado del pedido y tabla de validación de datos.
- Casos de prueba móviles y lista de comprobación de back-end.
- Informes de defectos y evidencias de ejecución.

## Herramientas

Postman, SQL, PostgreSQL, Jira, Figma, draw.io, Android Studio, Chrome DevTools, Chrome y Opera.

## Evidencias

Pendiente de incorporar versiones exportadas y anonimizadas de los entregables, capturas e informes de defectos. No se incluyen enlaces al servidor temporal de pruebas.

[Volver al portafolio](../../README.md)
