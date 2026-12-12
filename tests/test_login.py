from pages.login_page import LoginPage
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait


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

    wait.until(
        lambda d: d.find_element(
            AppiumBy.ACCESSIBILITY_ID,
            "View menu"
        )
    ).click()

    opcion_logout = wait.until(
        lambda d: d.find_element(
            AppiumBy.ACCESSIBILITY_ID,
            "Logout Menu Item"
        )
    )

    assert opcion_logout.is_displayed()