
from pages.login_page import LoginPage
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException


def test_login_exitoso(driver, test_data):
    login = LoginPage(driver)

    # Abrir el formulario de inicio de sesión
    login.abrir_login()

    # Seleccionar el usuario válido
    login.seleccionar_usuario(1)

    # Verificar los datos ingresados
    assert (
        login.obtener_usuario_ingresado()
        == test_data["login_exitoso"]["usuario"]
    )

    assert login.obtener_contrasena_ingresada() != ""

    # Iniciar sesión
    login.iniciar_sesion()

    # Verificar que el acceso fue exitoso
    wait = WebDriverWait(driver, 15)

    def abrir_menu(d):
        try:
            boton_menu = d.find_element(
                AppiumBy.ACCESSIBILITY_ID,
                "View menu"
            )

            if boton_menu.is_displayed() and boton_menu.is_enabled():
                boton_menu.click()
                return True

        except StaleElementReferenceException:
            return False

        return False

    wait.until(abrir_menu)

    opcion_logout = wait.until(
        lambda d: d.find_element(
            AppiumBy.ACCESSIBILITY_ID,
            "Logout Menu Item"
        )
    )

    assert opcion_logout.is_displayed()
