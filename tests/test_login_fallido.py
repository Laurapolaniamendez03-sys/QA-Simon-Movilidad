from pages.login_page import LoginPage


def test_login_usuario_bloqueado(driver, test_data):
    login = LoginPage(driver)

    # Abrir el formulario de inicio de sesión
    login.abrir_login()

    # Seleccionar el usuario bloqueado
    login.seleccionar_usuario(2)

    # Intentar iniciar sesión
    login.iniciar_sesion()

    # Validar el mensaje de error
    mensaje = login.obtener_mensaje_error()

    assert (
        mensaje
        == test_data["login_fallido"]["mensaje_esperado"]
    )