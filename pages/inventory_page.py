# pages/inventory_page.py

from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    """Page Object que encapsula los localizadores y acciones de la página de inventario."""

    # Localizadores internos de los elementos de la vista
    _TITLE = (By.CLASS_NAME, "title")
    _PRODUCTS = (By.CLASS_NAME, "inventory_item")
    _ADD_BUTTONS = (By.CSS_SELECTOR, "button[data-test*='add-to-cart']")
    _MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    _LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    _PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    _PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")
    _FILTRO = (By.CLASS_NAME, "product_sort_container")

    def __init__(self, driver):
        # Guardar la instancia del WebDriver y configurar una espera explícita de hasta 10 segundos
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_titulo(self):
        """Obtiene el título de la página de inventario."""
        return self.driver.find_element(*self._TITLE).text

    def obtener_productos(self):
        """Obtiene la lista de productos disponibles."""
        return self.driver.find_elements(*self._PRODUCTS)

    def obtener_nombre_primer_producto(self):
        # Buscar el nombre del primer producto dentro de la lista de ítems del inventario
        return self.obtener_productos()[0].find_element(*self._PRODUCT_NAME).text

    def obtener_precio_primer_producto(self):
        # Buscar el precio formateado del primer producto en el inventario
        return self.obtener_productos()[0].find_element(*self._PRODUCT_PRICE).text

    def menu_visible(self):
        # Verificar si el botón del menú hamburguesa está visible en pantalla
        return self.driver.find_element(*self._MENU_BUTTON).is_displayed()

    def filtro_visible(self):
        # Verificar si el selector de ordenamiento/filtro está visible en pantalla
        return self.driver.find_element(*self._FILTRO).is_displayed()

    def agregar_producto(self, nombre):
        # Recorrer los productos hasta encontrar el nombre indicado y hacer clic en su botón de acción
        productos = self.obtener_productos()
        for producto in productos:
            nombre_producto = producto.find_element(*self._PRODUCT_NAME).text
            if nombre_producto == nombre:
                producto.find_element(By.TAG_NAME, "button").click()
                return
        # Fallar explícitamente si el producto solicitado no existe en el inventario
        raise AssertionError(f"No se encontró el producto: {nombre}")

    def obtener_contador_carrito(self):
        # Esperar a que el badge del carrito sea visible y devolver su cantidad como texto
        return self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))).text

    def ir_al_carrito(self):
        # Esperar a que el ícono/enlace del carrito sea clickeable y navegar a la vista del carrito
        self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))).click()

    def hacer_logout(self):
        """Cierra la sesión del usuario."""
        # Abrir el menú lateral y esperar a que el enlace de cerrar sesión sea clickeable
        self.driver.find_element(*self._MENU_BUTTON).click()
        logout_link = self.wait.until(
            EC.element_to_be_clickable(self._LOGOUT_LINK)
        )
        logout_link.click()
        # Importación local para evitar dependencias circulares entre páginas
        from pages.login_page import LoginPage