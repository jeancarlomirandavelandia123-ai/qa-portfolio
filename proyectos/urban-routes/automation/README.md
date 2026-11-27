# Urban Routes | Código de automatización

Proyecto académico del Sprint 9 de TripleTen, 2026. La clase `UrbanRoutesPage` organiza los localizadores y métodos de interacción; `TestUrbanRoutes` contiene las nueve pruebas. La función auxiliar `retrieve_phone_code` se conserva del código académico original, donde está marcada como «no modificar». Solo debe utilizarse en la aplicación de pruebas autorizada.

## Requisitos

Python 3, Google Chrome, acceso a un servidor activo de Urban Routes de TripleTen y datos ficticios autorizados por la plataforma. Selenium y Pytest se instalan con `requirements.txt`. No se fijan versiones porque el ZIP original no registra las versiones instaladas. La compatibilidad de Chrome y WebDriver depende del entorno.

## Ejecución en Windows (Git Bash)

Desde esta carpeta `automation`, crear un entorno virtual e instalar dependencias:

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
```

Configurar las variables en la misma terminal, sustituyendo los marcadores por la URL activa (con `?lng=es`) y los datos de prueba autorizados. No usar tarjetas, teléfonos ni credenciales reales. No guardar estos valores en Git.

```bash
export URBAN_ROUTES_URL='<URL_DE_PRUEBAS>?lng=es'
export URBAN_ROUTES_FROM='<ORIGEN_DE_PRUEBA>'
export URBAN_ROUTES_TO='<DESTINO_DE_PRUEBA>'
export URBAN_ROUTES_PHONE='<TELEFONO_DE_PRUEBA>'
export URBAN_ROUTES_CARD_NUMBER='<TARJETA_DE_PRUEBA>'
export URBAN_ROUTES_CARD_CODE='<CODIGO_DE_PRUEBA>'
export URBAN_ROUTES_MESSAGE='<MENSAJE_DE_PRUEBA>'
```

Ejecutar toda la suite:

```bash
python -m pytest main.py -v
```

Ejecutar únicamente la prueba integrada:

```bash
python -m pytest main.py::TestUrbanRoutes::test_complete_taxi_order -v
```

## Alcance y cambios de presentación

- El README académico original declara nueve pruebas aprobadas; no se incluye un registro de ejecución independiente.
- La adaptación retira valores de configuración del repositorio y valida su presencia al iniciar las pruebas. No cambia las aserciones ni los localizadores originales.
- Se conserva el auxiliar académico de confirmación telefónica y la estructura original del código; no se atribuye como desarrollo propio el material suministrado por el curso.
- Se conserva incluso una aserción repetida en la prueba de Comfort y el método auxiliar de espera de información del conductor que no se invoca en las nueve pruebas. Son oportunidades de mantenimiento, no resultados nuevos.
- No se ha ejecutado esta adaptación contra el servidor académico; requiere verificación funcional en un entorno autorizado.

[Volver al caso de estudio](../README.md)
