from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.login_page import LoginPage
import pytest 
from utils.reader import read_users_csv
from utils.logger import logger

@pytest.mark.parametrize("data", read_users_csv())
def test_login(driver,data):
    """Prueba de interfaz (UI) que valida el inicio de sesión para usuarios válidos e inválidos."""
    # Configurar espera explícita con un tiempo máximo de 5 segundos
    wait = WebDriverWait(driver, 5)
    try:
        logger.info("Iniciando prueba de login")
        # Instanciar el Page Object correspondiente a la pantalla de login
        login_page = LoginPage(driver)

        # Abre la página de login y ejecuta el flujo completo
        logger.info("Pagina abierta correctamente e ingreso de credenciales")
        login_page.abrir().login_completo(data["usuario"], data["password"])

        # Flujo para credenciales válidas
        if data["tipo_usuario"] == "True":
            # Verifica que la URL haya cambiado a la ruta del inventario
            print(data["tipo_usuario"])
            wait.until(EC.url_contains("/inventory.html"))
            assert "/inventory.html" in driver.current_url
            logger.info("Login exitoso")

            # Valida que el texto del logo principal sea correcto
            logo = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "app_logo")))
            assert logo.text == "Swag Labs"

            # Valida que el título de la sección corresponda a los productos
            titulo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='title']")))
            assert titulo.text == "Products"

        # Flujo para credenciales inválidas
        elif data["tipo_usuario"] == "False":
            # Obtener el mensaje de error mostrado en pantalla y verificar su contenido esperado
            error = login_page.obtener_mensaje_error()
            assert "Epic sad" in error
            assert "Epic sadface" in error
            logger.info("Prueba de mensaje de error valida")
    except Exception:
        # Registrar el stack trace completo si ocurre un fallo en la navegación o aserciones
        logger.exception("Error durante la prueba de login")
        raise
        
