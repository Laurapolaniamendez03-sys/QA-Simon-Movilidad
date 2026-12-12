import os
from pathlib import Path

import pytest
from dotenv import load_dotenv


# Identificar la carpeta principal del proyecto
ROOT_DIR = Path(__file__).resolve().parents[1]

# Cargar las variables del archivo .env
load_dotenv(ROOT_DIR / ".env")

# Obtener la URL base de la API
BASE_URL = os.getenv("BASE_URL")


@pytest.fixture
def api_url():
    if not BASE_URL:
        pytest.fail(
            "No se encontró BASE_URL. Revisa el archivo .env."
        )

    return BASE_URL.rstrip("/")
