from pages.product_page import ProductPage
from pages.cart_page import CartPage


def test_agregar_producto_carrito(driver, test_data):
    producto = ProductPage(driver)
    carrito = CartPage(driver)

    # Abrir el producto
    titulo = producto.abrir_primer_producto(
        test_data["producto"]["nombre"]
    )

    assert titulo.text == test_data["producto"]["nombre"]

    # Agregarlo al carrito
    producto.agregar_al_carrito()

    # Abrir el carrito
    carrito.abrir_carrito()

    # Verificar el producto y su cantidad
    assert (
        carrito.obtener_nombre_producto()
        == test_data["producto"]["nombre"]
    )

    assert (
        carrito.obtener_cantidad()
        == test_data["producto"]["cantidad"]
    )

    assert (
        carrito.obtener_contador_carrito()
        == test_data["producto"]["cantidad"]
    )

    # Guardar evidencia
    carrito.guardar_evidencia("evidencias/carrito.png")