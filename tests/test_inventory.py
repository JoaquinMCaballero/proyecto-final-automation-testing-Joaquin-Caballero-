from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger

def test_inventory(driver):
    """Prueba de interfaz (UI) que verifica los elementos y datos principales de la página de inventario."""
    try:
        logger.info("Inicializando la prueba de Inventario")
        # Instanciar el Page Object correspondiente a la pantalla de inventario
        inventory_page = InventoryPage(driver)

        # Abrir el login e iniciar sesión con un usuario estándar válido para acceder al inventario
        logger.info("Pagina abierta correctamente e ingreso de credenciales")
        LoginPage(driver).abrir().login_completo("standard_user", "secret_sauce")
        logger.info("Sesion iniciada correctamente")

        # Obtener la lista de productos mostrados en la vista de inventario
        productos = inventory_page.obtener_productos()
        logger.info("Productos de la pagina web capturados")

        # Verificar que exista al menos un producto renderizado en la página
        assert len(productos) > 0
        logger.info("Prueba de cantidad de productos validada")

        # Comprobar que el nombre y el precio del primer producto coincidan con los valores esperados
        assert inventory_page.obtener_nombre_primer_producto() == "Sauce Labs Backpack"
        assert inventory_page.obtener_precio_primer_producto() == "$29.99"
        logger.info("Prueba de integradad de la informacion de los productos validada")

        # Validar que el menú de navegación esté visible en la interfaz
        assert inventory_page.menu_visible()
        logger.info("Prueba de visibilidad del menu en la pagina validada")

        # Validar que el control de ordenamiento/filtro esté visible en la interfaz
        assert inventory_page.filtro_visible()
        logger.info("Prueba de visibilidad del filtro en la pagina validada")

    except Exception:
        # Registrar el stack trace completo si falla alguna acción o aserción de la prueba
        logger.exception("Error durante la prueba de Inventario")
        raise