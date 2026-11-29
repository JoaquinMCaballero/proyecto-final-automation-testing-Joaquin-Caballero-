from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    """Page Object que encapsula los localizadores y acciones de la vista del carrito de compras."""

    def __init__(self, driver):
        # Guardar la instancia del WebDriver y configurar una espera explícita de hasta 10 segundos
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_nombre_producto(self):
        # Esperar a que el nombre del producto sea visible en el carrito y devolver su texto
        return self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item_name"))).text

    def obtener_precio_producto(self):
        # Esperar a que el precio sea visible, quitar el símbolo '$' y convertirlo a flotante
        precio = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item_price"))).text
        return float(precio.replace("$", ""))