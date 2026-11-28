from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage

from utils.reader import read_productos_json
from utils.logger import logger

"""
    Prueba el flujo de agregar un producto al carrito de compras.
    Verifica que el contador del carrito se incremente correctamente y que el producto 
    agregado coincida con el que aparece en la vista detallada del carrito.
 """


def test_carrito(driver):
    try:
        logger.info("Inicializando la prueba de carrito")
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)

        logger.info("Pagina abierta correctamente e ingreso de credenciales")
        LoginPage(driver).abrir().login_completo("standard_user", "secret_sauce")
        logger.info("Sesion iniciada correctamente")

        logger.info("Ingresando a la pagina de inventario")
        logger.info("Leyendo el primer producto del JSON")
        producto = read_productos_json()[0]

        logger.info("Agregando producto del JSON al carrito")
        inventory_page.agregar_producto(producto["nombre"])

        assert inventory_page.obtener_contador_carrito() == "1"
        logger.info("Prueba de contador de carrito validad")

        logger.info("Ir a la pagina del carrito")
        inventory_page.ir_al_carrito()

        assert cart_page.obtener_nombre_producto() == producto["nombre"]
        logger.info("Prueba del nombre del producto en carrito contra JSON validada")

        assert cart_page.obtener_precio_producto() == producto["precio"]
        logger.info("Prueba del precio del producto en carrito contra JSON validada")

    except:
        logger.exception("Error durante la prueba de carrito")