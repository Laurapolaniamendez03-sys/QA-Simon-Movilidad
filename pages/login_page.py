
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def abrir_login(self):
        # Abrir el menú
        self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ACCESSIBILITY_ID,
                "View menu"
            )
        ).click()

        # Entrar a Login
        self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ACCESSIBILITY_ID,
                "Login Menu Item"
            )
        ).click()

    def seleccionar_usuario(self, numero):
        usuario = self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ID,
                f"com.saucelabs.mydemoapp.android:id/username{numero}TV"
            )
        )
        usuario.click()

    def obtener_usuario_ingresado(self):
        campo = self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ID,
                "com.saucelabs.mydemoapp.android:id/nameET"
            )
        )
        return campo.get_attribute("text")

    def obtener_contrasena_ingresada(self):
        campo = self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ID,
                "com.saucelabs.mydemoapp.android:id/passwordET"
            )
        )
        return campo.get_attribute("text")

    def iniciar_sesion(self):
        self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ID,
                "com.saucelabs.mydemoapp.android:id/loginBtn"
            )
        ).click()

    def obtener_mensaje_error(self):
        mensaje = self.wait.until(
            lambda d: d.find_element(
                AppiumBy.ID,
                "com.saucelabs.mydemoapp.android:id/passwordErrorTV"
            )
        )
        return mensaje.text