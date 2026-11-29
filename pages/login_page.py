# pages/inventory_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    """Page Object que encapsula los localizadores y acciones de la página de inicio de sesión."""

    # URL base de la aplicación bajo prueba
    URL = "https://www.saucedemo.com/"

    # Localizadores internos de los campos y controles del formulario de login
    _USER_INPUT = (By.ID, "user-name")
    _PASS_INPUT = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login-button")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, ".error > h3")

    def __init__(self, driver):
        # Guardar la instancia del WebDriver y configurar una espera explícita de hasta 10 segundos
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def abrir(self):
        # Navegar a la URL de login y retornar self para encadenar métodos (fluent interface)
        self.driver.get(self.URL)
        return self

    def completar_usuario(self, usuario: str):
        # Esperar a que el campo de usuario sea visible, limpiar su contenido y escribir el valor
        campo = self.wait.until(EC.visibility_of_element_located(self._USER_INPUT))
        campo.clear()
        campo.send_keys(usuario)
        return self

    def completar_clave(self, clave: str):
        # Localizar el campo de contraseña, limpiar cualquier texto previo e ingresar la clave
        campo = self.driver.find_element(*self._PASS_INPUT)
        campo.clear()
        campo.send_keys(clave)
        return self

    def hacer_clic_login(self):
        # Hacer clic en el botón para enviar el formulario de inicio de sesión
        self.driver.find_element(*self._LOGIN_BUTTON).click()
        return self

    def login_completo(self, usuario, clave):
        # Ejecutar el flujo completo de inicio de sesión: usuario, contraseña y clic en login
        self.completar_usuario(usuario)
        self.completar_clave(clave)
        self.hacer_clic_login()
        return self

    def esta_error_visible(self) -> bool:
        # Verificar si el mensaje de error aparece dentro del tiempo de espera; devolver False si expira
        try:
            self.wait.until(EC.visibility_of_element_located(self._ERROR_MESSAGE))
            return True
        except:
            return False

    def obtener_mensaje_error(self) -> str:
        # Devolver el texto del mensaje de error si está visible, o una cadena vacía en caso contrario
        if self.esta_error_visible():
            return self.driver.find_element(*self._ERROR_MESSAGE).text
        return ""