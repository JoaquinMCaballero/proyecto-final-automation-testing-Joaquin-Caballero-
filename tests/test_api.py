import requests
from utils.logger import logger

def test_obtener_usuario(base_url, headers):
    """Verifica que el endpoint GET /users/2 responda correctamente con los datos del usuario esperado."""
    try:
        # Construir la URL completa del recurso a consultar
        url = f"{base_url}/users/2"

        # Enviar la petición GET incluyendo las cabeceras configuradas
        response = requests.get(url, headers=headers)

        # Validar que el código de estado HTTP sea 200 (OK)
        codigo = response.status_code
        assert codigo == 200

        # Verificar que el tipo de contenido de la respuesta sea JSON
        assert "application/json" in response.headers["Content-Type"]

        # Parsear el cuerpo de la respuesta como JSON
        data = response.json()

        # Validar la estructura general del JSON y que "data" sea un diccionario
        assert isinstance(data, dict)
        assert "data" in data
        assert isinstance(data["data"], dict)

        # Comprobar que existan todos los campos obligatorios del usuario
        assert "id" in data["data"]
        assert "email" in data["data"]
        assert "first_name" in data["data"]
        assert "last_name" in data["data"]

        # Verificar los valores específicos esperados para el usuario con ID 2
        assert data["data"]["id"] == 2
        assert data["data"]["email"] == "janet.weaver@reqres.in"

        # Asegurar que el tiempo de respuesta sea menor a 2 segundos
        assert response.elapsed.total_seconds() < 2
    except Exception:
        # Registrar el stack trace completo si falla la petición o alguna aserción
        logger.exception("Error durante la prueba de API test_obtener_usuario")
        raise

def test_crear_usuario(base_url,headers):
    """Prueba de integración que verifica la creación exitosa de un usuario mediante POST /users/."""
    try:
        # Construir el endpoint de creación de usuarios a partir de la URL base
        url = f"{base_url}/users/"

        # Definir el payload con los datos de prueba del nuevo usuario
        usuario = {
            "email": "jose.montezuma@bue.edu.ar",
            "first_name": "Jose",
            "last_name": "Montezuma",
            "job": "Instructor"
        }

        # Enviar la petición POST con el cuerpo JSON y las cabeceras requeridas
        response = requests.post(url, headers=headers, json=usuario)

        # Verificar que el recurso se haya creado correctamente (HTTP 201 Created)
        assert response.status_code == 201

        # Confirmar que la respuesta tenga formato JSON en la cabecera Content-Type
        assert "application/json" in response.headers["Content-Type"]

        # Parsear el cuerpo JSON y comprobar que existan los campos esperados
        data = response.json()
        assert "email" in data
        assert "first_name" in data
        assert "last_name" in data
        assert "id" in data

        # Validar que los datos devueltos coincidan con los enviados en la solicitud
        assert data["email"] == usuario["email"]
        assert data["first_name"] == usuario["first_name"]

        # Comprobar que el tiempo de respuesta esté dentro del límite aceptable (< 2 s)
        assert response.elapsed.total_seconds() < 2
    except Exception:
        # Registrar el stack trace completo si falla la petición o alguna aserción
        logger.exception("Error durante la prueba de API test_crear_usuario")
        raise

def test_eliminar_usuario(base_url,headers):
    """Prueba de integración que verifica la eliminación exitosa de un usuario mediante DELETE /users/2."""
    try:
        # Construir el endpoint del usuario a eliminar a partir de la URL base
        url = f"{base_url}/users/2"

        # Enviar la petición DELETE con las cabeceras requeridas
        response = requests.delete(url, headers=headers)

        # Verificar que la eliminación se haya completado sin contenido (HTTP 204 No Content)
        assert response.status_code == 204

        # Comprobar que la cabecera Content-type no esté presente en la respuesta
        assert "Content-type" not in response.headers

        # Confirmar que el cuerpo de la respuesta esté vacío
        assert len(response.content) == 0

        # Verificar que el tiempo de respuesta esté dentro del límite aceptable (< 2 s)
        assert response.elapsed.total_seconds() < 2
    except Exception:
        # Registrar el stack trace completo si falla la petición o alguna aserción
        logger.exception("Error durante la prueba de API test_eliminar_usuario")
        raise