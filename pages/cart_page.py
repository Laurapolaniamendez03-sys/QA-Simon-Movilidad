from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def abrir_carrito(self):
        carrito = self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ACCESSIBILITY_ID,
                "View cart"
            )
        )
        carrito.click()

    def obtener_nombre_producto(self):
        producto = self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ID,
                "com.saucelabs.mydemoapp.android:id/titleTV"
            )
        )
        return producto.text

    def obtener_cantidad(self):
        cantidad = self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ID,
                "com.saucelabs.mydemoapp.android:id/noTV"
            )
        )
        return cantidad.text

    def obtener_contador_carrito(self):
        contador = self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ID,
                "com.saucelabs.mydemoapp.android:id/cartTV"
            )
        )
        return contador.text

    def guardar_evidencia(self, ruta):
        self.driver.save_screenshot(ruta)
