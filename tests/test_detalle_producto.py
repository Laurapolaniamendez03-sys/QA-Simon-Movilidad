from pages.product_page import ProductPage


def test_navegacion_detalle_producto(driver, test_data):
    producto = ProductPage(driver)

    titulo = producto.abrir_primer_producto(
        test_data["producto"]["nombre"]
    )

    assert titulo.text == test_data["producto"]["nombre"]

    precio = producto.obtener_precio()

    assert precio == test_data["producto"]["precio"]