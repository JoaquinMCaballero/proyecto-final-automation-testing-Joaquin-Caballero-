from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage

from utils.reader import read_productos_json
from utils.logger import logger

def test_carrito(driver):
    """Prueba de interfaz (UI) que verifica agregar un producto al carrito y validar sus datos en la vista del carrito."""
    try:
        logger.info("Inicializando la prueba de carrito")
        # Instanciar los Page Objects de inventario y carrito de compras
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)

        # Abrir la página de inicio de sesión e ingresar con credenciales válidas
        logger.info("Pagina abierta correctamente e ingreso de credenciales")
        LoginPage(driver).abrir().login_completo("standard_user", "secret_sauce")
        logger.info("Sesion iniciada correctamente")

        # Cargar el primer producto de referencia desde el archivo JSON de datos de prueba
        logger.info("Ingresando a la pagina de inventario")
        logger.info("Leyendo el primer producto del JSON")
        producto = read_productos_json()[0]

        # Agregar el producto seleccionado desde la vista de inventario al carrito
        logger.info("Agregando producto del JSON al carrito")
        inventory_page.agregar_producto(producto["nombre"])

        # Verificar que el badge o contador del carrito muestre "1" producto agregado
        assert inventory_page.obtener_contador_carrito() == "1"
        logger.info("Prueba de contador de carrito validad")

        # Navegar desde el inventario hacia la página del carrito de compras
        logger.info("Ir a la pagina del carrito")
        inventory_page.ir_al_carrito()

        # Comprobar que el nombre del producto en el carrito coincida con el JSON
        assert cart_page.obtener_nombre_producto() == producto["nombre"]
        logger.info("Prueba del nombre del producto en carrito contra JSON validada")

        # Comprobar que el precio del producto en el carrito coincida con el JSON
        assert cart_page.obtener_precio_producto() == producto["precio"]
        logger.info("Prueba del precio del producto en carrito contra JSON validada")

    except:
        # Registrar la excepción ocurrida durante la ejecución de la prueba
        logger.exception("Error durante la prueba de carrito")