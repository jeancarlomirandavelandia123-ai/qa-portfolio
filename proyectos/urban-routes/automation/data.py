"""Configuración local del entorno académico autorizado; sin datos de prueba publicados."""
import os

urban_routes_url = os.getenv("URBAN_ROUTES_URL", "")
address_from = os.getenv("URBAN_ROUTES_FROM", "")
address_to = os.getenv("URBAN_ROUTES_TO", "")
phone_number = os.getenv("URBAN_ROUTES_PHONE", "")
card_number = os.getenv("URBAN_ROUTES_CARD_NUMBER", "")
card_code = os.getenv("URBAN_ROUTES_CARD_CODE", "")
message_for_driver = os.getenv("URBAN_ROUTES_MESSAGE", "")


def validate_configuration():
    required = {
        "URBAN_ROUTES_URL": urban_routes_url,
        "URBAN_ROUTES_FROM": address_from,
        "URBAN_ROUTES_TO": address_to,
        "URBAN_ROUTES_PHONE": phone_number,
        "URBAN_ROUTES_CARD_NUMBER": card_number,
        "URBAN_ROUTES_CARD_CODE": card_code,
        "URBAN_ROUTES_MESSAGE": message_for_driver,
    }
    missing = [key for key, value in required.items() if not value.strip()]
    if missing:
        raise RuntimeError("Configura las variables de prueba: " + ", ".join(missing))
