import requests
import uuid
from jsonschema import validate


def test_consultar_post(api_url):
    respuesta = requests.get(
        f"{api_url}/posts/1",
        timeout=10
    )

    assert respuesta.status_code == 200
    assert "application/json" in respuesta.headers["Content-Type"]

    datos = respuesta.json()

    esquema = {
        "type": "object",
        "properties": {
            "userId": {"type": "integer"},
            "id": {"type": "integer"},
            "title": {"type": "string"},
            "body": {"type": "string"}
        },
        "required": ["userId", "id", "title", "body"],
        "additionalProperties": False
    }

    validate(instance=datos, schema=esquema)

    # Verificar tiempo de respuesta
    assert respuesta.elapsed.total_seconds() < 1.5


def test_crear_post(api_url):
    identificador = uuid.uuid4().hex

    datos_enviados = {
        "title": f"Prueba QA {identificador}",
        "body": "Registro creado mediante automatización",
        "userId": 1
    }

    respuesta = requests.post(
        f"{api_url}/posts",
        json=datos_enviados,
        timeout=10
    )

    assert respuesta.status_code == 201

    datos_recibidos = respuesta.json()

    assert "id" in datos_recibidos
    assert datos_recibidos["title"] == datos_enviados["title"]
    assert datos_recibidos["body"] == datos_enviados["body"]
    assert datos_recibidos["userId"] == datos_enviados["userId"]


def test_recurso_inexistente(api_url):
    respuesta = requests.get(
        f"{api_url}/recurso_inexistente",
        timeout=10
    )

    assert respuesta.status_code == 404