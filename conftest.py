import pytest
import json
from pathlib import Path
from appium import webdriver
from appium.options.android import UiAutomator2Options


@pytest.fixture
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "Samsung Galaxy A32"
    options.udid = "RF8T601CWQM"
    options.automation_name = "UiAutomator2"
    options.app_package = "com.saucelabs.mydemoapp.android"
    options.app_activity = (
        "com.saucelabs.mydemoapp.android.view.activities.SplashActivity"
    )
    options.app_wait_activity = "*"
    options.no_reset = False

    appium_driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )

    yield appium_driver

    appium_driver.quit()


@pytest.fixture
def test_data():
    ruta = Path(__file__).resolve().parent / "test_data.json"

    with open(ruta, "r", encoding="utf-8") as archivo:
        return json.load(archivo)