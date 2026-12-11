from appium import webdriver
from appium.options.android import UiAutomator2Options

options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "Samsung Galaxy A32"
options.udid = "RF8T601CWQM"
options.automation_name = "UiAutomator2"
options.app_package = "com.saucelabs.mydemoapp.android"
options.app_activity = "com.saucelabs.mydemoapp.android.view.activities.SplashActivity"
options.app_wait_activity = "*"
options.no_reset = False

driver = webdriver.Remote(
    "http://127.0.0.1:4723",
    options=options
)

print("¡Appium se conectó correctamente!")
print("Aplicación abierta:", driver.current_package)
print("Actividad actual:", driver.current_activity)

driver.quit()