from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait


class ProductPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def abrir_primer_producto(self, nombre_esperado):
        # Esperar a que cargue el catálogo
        self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ID,
                "com.saucelabs.mydemoapp.android:id/titleTV"
            )
        )

        # Pulsar la imagen del primer producto
        imagen = self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ID,
                "com.saucelabs.mydemoapp.android:id/productIV"
            )
        )
        imagen.click()

        # Esperar el nombre exacto en el detalle
        return self.wait.until(
            lambda d: (
                elemento
                if elemento.text == nombre_esperado
                else False
            )
            if (elemento := d.find_element(
                AppiumBy.ID,
                "com.saucelabs.mydemoapp.android:id/productTV"
            ))
            else False
        )

    def obtener_precio(self):
        precio = self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ID,
                "com.saucelabs.mydemoapp.android:id/priceTV"
            )
        )
        return precio.text

    def agregar_al_carrito(self):
        boton = self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ID,
                "com.saucelabs.mydemoapp.android:id/cartBt"
            )
        )
        boton.click()
