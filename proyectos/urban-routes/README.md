# Urban Routes | Web Test Automation

**Contexto:** proyecto académico del Sprint 9 del bootcamp de QA Engineer de TripleTen, 2026.

## Objetivo

Automatizar pruebas funcionales de una aplicación web de solicitud de transporte y verificar el comportamiento de las funcionalidades que intervienen en el proceso de pedido.

## Mi contribución

- Desarrollé pruebas automatizadas con Python, Selenium WebDriver y Pytest.
- Organicé localizadores y métodos mediante el patrón Page Object Model (POM).
- Utilicé localizadores CSS y XPath, esperas explícitas y aserciones para verificar resultados.
- Automaticé pruebas de introducción de direcciones, selección de tarifas, registro del número de teléfono, métodos de pago, mensajes al conductor y servicios complementarios.
- Configuré el entorno de pruebas en PyCharm y resolví problemas de compatibilidad entre Chrome y WebDriver.
- Ejecuté casos de prueba independientes y gestioné el código fuente con Git y GitHub.

## Enfoque técnico

| Elemento | Aplicación |
| --- | --- |
| Selenium WebDriver | Interacción automatizada con elementos del navegador. |
| Page Object Model | Separación de localizadores y métodos respecto de los casos de prueba. |
| WebDriverWait | Esperas explícitas para condiciones de la interfaz. |
| Pytest | Organización y ejecución de pruebas. |
| Aserciones | Verificación de resultados esperados. |
| Git y GitHub | Control de versiones del código. |

## Resultados y entregables

El código original contiene nueve pruebas automatizadas. El README académico registra **9 pruebas aprobadas (PASSED)** en la verificación original. No se adjunta un registro de Pytest de esa ejecución ni se ha realizado una nueva ejecución para el portafolio.

| Prueba | Verificación principal |
| --- | --- |
| `test_set_route` | Direcciones de origen y destino. |
| `test_select_comfort` | Tarifa Comfort seleccionada. |
| `test_set_phone` | Cierre del formulario tras confirmar el teléfono. |
| `test_add_card` | Tarjeta seleccionada como método de pago. |
| `test_message_for_driver` | Mensaje introducido correctamente. |
| `test_blanket_and_tissues` | Opción de manta y pañuelos activada. |
| `test_two_ice_creams` | Contador igual a dos. |
| `test_request_taxi` | Aparición del modal Buscar automóvil. |
| `test_complete_taxi_order` | Flujo integrado de pedido hasta el modal de búsqueda. |

La prueba E2E verifica la configuración del pedido y la aparición del modal de búsqueda; no comprueba la llegada del conductor ni la finalización del viaje.

## Herramientas

Python, Selenium WebDriver, Pytest, PyCharm, Chrome, Git y GitHub.

## Evidencias y código

- [Código de automatización: main.py](automation/main.py).
- [Configuración de datos: data.py](automation/data.py).
- [Dependencias](automation/requirements.txt).
- [Instrucciones de ejecución y alcance](automation/README.md).

La publicación del código académico está autorizada por TripleTen, según la confirmación recibida. Esta versión deriva del proyecto académico original `qa-project-Urban-Routes-es`. Se retiraron la URL temporal y los datos de prueba de la configuración; se conserva la lógica de las pruebas. No se han ejecutado nuevamente las pruebas en el entorno académico.

[Volver al portafolio](../../README.md)
