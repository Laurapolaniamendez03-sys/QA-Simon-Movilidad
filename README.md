# Proyecto de Automatización QA – Simón Movilidad

## 1. Descripción

Proyecto de automatización de pruebas funcionales para una aplicación móvil Android y de pruebas de servicios API REST.

El objetivo es validar funcionalidades principales de una aplicación de comercio electrónico mediante pruebas automatizadas, aplicando buenas prácticas de organización, reutilización de código y validación de resultados.

El proyecto utiliza Sauce Labs My Demo App como aplicación móvil de prueba y JSONPlaceholder como servicio API independiente.

## 2. Tecnologías utilizadas

| Tecnología | Uso |

|---|---|

| Python | Lenguaje de programación |

| Pytest | Ejecución y organización de pruebas |

| Appium | Automatización de la aplicación Android |

| UiAutomator2 | Interacción con el dispositivo Android |

| Appium-Python-Client | Comunicación entre Python y Appium |

| Requests | Envío de solicitudes HTTP |

| JSON Schema | Validación de estructuras JSON |

| python-dotenv | Lectura de variables de entorno |

| Android Debug Bridge (ADB) | Comunicación con el dispositivo Android |

## 3. Estructura del proyecto

```text

QA-Simon-Movilidad/

│

├── api_tests/

│   ├── __init__.py

│   ├── conftest.py

│   └── test_api.py

│

├── pages/

│   ├── cart_page.py

│   ├── login_page.py

│   └── product_page.py

│

├── tests/

│   ├── test_carrito.py

│   ├── test_detalle_producto.py

│   ├── test_login.py

│   └── test_login_fallido.py

│

├── evidencias/

│   └── carrito.png

│

├── .env.example

├── .gitignore

├── AI_USAGE.md

├── conftest.py

├── README.md

├── requirements.txt

├── TEST_CASES.md

└── test_data.json

```

## 4. Requisitos previos

El entorno utilizado para desarrollar y ejecutar las pruebas fue:

| Herramienta | Versión |

|---|---|

| Sistema operativo | Windows 11 |

| Python | 3.14.3 |

| Node.js | 26.15.0 |

| npm | 11.21.3 |

| Appium | 4.1.0 |

| UiAutomator2 | 10.7.1 |

| Appium-Python-Client | 6.7.0 |

| Pytest | 9.2.0 |

| Requests | 2.32.5 |

| jsonschema | 4.26.0 |

| python-dotenv | 1.2.4 |

| Java (JDK de Android Studio) | OpenJDK 21.0.7 |

| Android SDK Platform | 36 |

| Android Build Tools | 35.0.0 y 36.1.0 |

| Android Platform-Tools | 36.0.0 |

También se requiere:

- Android Studio o una instalación del Android SDK.

- Un dispositivo Android físico con depuración USB habilitada.

- La aplicación Sauce Labs My Demo App instalada en el dispositivo.

- Conexión a internet para ejecutar las pruebas de API.

- Git para clonar el repositorio.

Las versiones indicadas corresponden al entorno utilizado durante el desarrollo. Se recomienda mantener versiones compatibles de las herramientas al configurar otro equipo.

## 5. Instalación y configuración

### 5.1. Clonar el repositorio

```bash

git clone https://github.com/Laurapolaniamendez03-sys/QA-Simon-Movilidad.git

cd QA-Simon-Movilidad

```

### 5.2. Instalar las dependencias de Python

Se recomienda utilizar un entorno virtual:

```bash

python -m venv .venv

```

Activarlo en Windows:

```cmd

.venv\Scripts\activate

```

Instalar las dependencias:

```bash

python -m pip install -r requirements.txt

```

### 5.3. Instalar y configurar Appium

Instalar Appium mediante npm:

```bash

npm install -g appium

```

Instalar el driver UiAutomator2:

```bash

appium driver install uiautomator2

```

Comprobar la instalación:

```bash

appium --version

appium driver list --installed

```

### 5.4. Configurar Java y Android SDK

Configurar las variables de entorno en Windows, ajustando las rutas de acuerdo con la ubicación de las instalaciones:

```cmd

set "JAVA_HOME=C:\Program Files\Android\Android Studio\jbr"

set "ANDROID_HOME=%LOCALAPPDATA%\Android\Sdk"

set "ANDROID_SDK_ROOT=%ANDROID_HOME%"

```

Estas instrucciones configuran las variables para la ventana actual de CMD. Para utilizarlas en otras sesiones, deben configurarse como variables de entorno de Windows.

Comprobar Java:

```cmd

"%JAVA_HOME%\bin\java.exe" -version

```

Comprobar ADB:

```cmd

"%ANDROID_HOME%\platform-tools\adb.exe" version

```

Verificar los requisitos de UiAutomator2:

```cmd

appium driver doctor uiautomator2

```

### 5.5. Configurar el dispositivo Android

Para ejecutar las pruebas móviles se utiliza un dispositivo Android físico.

Pasos:

1. Activar las opciones de desarrollador del dispositivo.

2. Habilitar la depuración USB.

3. Conectar el teléfono al computador mediante USB.

4. Autorizar la conexión cuando el dispositivo lo solicite.

5. Verificar la conexión:

```cmd

"%ANDROID_HOME%\platform-tools\adb.exe" devices

```

El dispositivo debe aparecer con el estado `device`.

La configuración del dispositivo utilizado se encuentra en `conftest.py`. Si se conecta otro teléfono, se debe actualizar el valor de `options.udid` con el identificador que muestra el comando anterior.

La aplicación Sauce Labs My Demo App debe estar instalada antes de ejecutar las pruebas móviles. El paquete utilizado es:

```text

com.saucelabs.mydemoapp.android

```

**Descarga e instalación de la aplicación:**

Descargar el APK oficial de Sauce Labs desde:

https://github.com/saucelabs/my-demo-app-android/releases/download/2.3.0/mda-2.3.0-27.apk

Conectar el dispositivo Android al computador y ejecutar desde CMD, ajustando la ruta del archivo descargado:

```cmd
"%ANDROID_HOME%\platform-tools\adb.exe" install "C:\ruta\al\archivo\mda-2.3.0-27.apk"
```

Verificar la instalación:

```cmd
"%ANDROID_HOME%\platform-tools\adb.exe" shell pm path com.saucelabs.mydemoapp.android
```

El proyecto utiliza un dispositivo físico porque permitió ejecutar las pruebas directamente en el teléfono disponible durante el desarrollo, sin depender de un emulador.

### 5.6. Configurar las variables de entorno de API

Crear un archivo `.env` en la raíz del proyecto tomando como referencia `.env.example`.

Contenido:

```env

BASE_URL=https://jsonplaceholder.typicode.com

```

La variable `BASE_URL` contiene la dirección base utilizada por las pruebas de API.

El archivo `.env` está excluido del control de versiones mediante `.gitignore`. No se deben publicar archivos con información privada o credenciales.

## 6. Ejecución de las pruebas

Los siguientes comandos deben ejecutarse desde la raíz del proyecto.

### 6.1. Iniciar el servidor Appium

Abrir una ventana de CMD, configurar las variables de entorno y ejecutar:

```cmd

set "JAVA_HOME=C:\Program Files\Android\Android Studio\jbr"

set "ANDROID_HOME=%LOCALAPPDATA%\Android\Sdk"

set "ANDROID_SDK_ROOT=%ANDROID_HOME%"

appium

```

Mantener esta ventana abierta durante la ejecución de las pruebas móviles.

### 6.2. Ejecutar todas las pruebas

Desde otra ventana de CMD:

```bash

python -m pytest -v

```

### 6.3. Ejecutar solamente las pruebas móviles

```bash

python -m pytest tests -v

```

### 6.4. Ejecutar solamente las pruebas de API

```bash

python -m pytest api_tests -v

```

### 6.5. Ejecutar una prueba específica

Ejemplo:

```bash

python -m pytest tests/test_login.py -v

```

## 7. Organización y buenas prácticas

### Automatización móvil

Se utiliza el patrón Page Object Model (POM) para separar los elementos y acciones de cada pantalla de los casos de prueba.

Las clases de página se encuentran en `pages/`:

- `LoginPage`: acciones relacionadas con el inicio de sesión.

- `ProductPage`: navegación y acciones sobre productos.

- `CartPage`: operaciones y validaciones del carrito.

Las pruebas se encuentran en `tests/` y utilizan fixtures de Pytest para inicializar y cerrar las sesiones de Appium.

Se emplean selectores por Accessibility ID y resource-id, junto con esperas explícitas para mejorar la estabilidad de las interacciones.

Los datos utilizados en las pruebas móviles están separados en `test_data.json`.

### Automatización API

Las pruebas se encuentran en `api_tests/` y utilizan Requests para enviar solicitudes HTTP.

Se validan:

- Códigos de respuesta HTTP.

- Encabezados Content-Type.

- Estructura de respuestas mediante JSON Schema.

- Creación de recursos con datos dinámicos.

- Tiempo de respuesta de una consulta GET.

- Respuestas negativas ante recursos inexistentes.

La URL base se obtiene desde variables de entorno mediante `python-dotenv`.

### Justificación de las herramientas

Se seleccionó Appium porque permite automatizar aplicaciones Android mediante interacciones con elementos de la interfaz y utilizar un dispositivo físico.

Python se utilizó por su sintaxis sencilla y por la disponibilidad de librerías para automatización móvil y pruebas de API.

Pytest permite organizar los casos de prueba, reutilizar configuraciones mediante fixtures y ejecutar las pruebas de manera individual o agrupada.

El patrón Page Object Model facilita la reutilización de acciones y el mantenimiento de los selectores de la aplicación.

## 8. Resultados de ejecución

En las ejecuciones integradas realizadas durante el desarrollo se obtuvieron los siguientes resultados:

| Módulo | Pruebas aprobadas |

|---|---:|

| Automatización móvil | 4 |

| Automatización API | 3 |

| **Total** | **7** |

Resultado registrado: **7 pruebas aprobadas de 7 ejecutadas**.

Los resultados corresponden a las ejecuciones realizadas durante el desarrollo. Para verificar el estado actual, se recomienda ejecutar nuevamente la suite completa.

Para reproducir las pruebas móviles es necesario contar con el dispositivo Android conectado, Appium activo, la aplicación instalada y el identificador del dispositivo correctamente configurado.

## 9. Documentación adicional

- `TEST_CASES.md`: descripción de los escenarios de prueba, precondiciones, pasos, resultados esperados y prioridades.

- `AI_USAGE.md`: documentación del uso de herramientas de inteligencia artificial durante el desarrollo del proyecto.

- `requirements.txt`: dependencias de Python y sus versiones.

## 10. Consideraciones

JSONPlaceholder es un servicio de prueba que simula operaciones sobre recursos REST. Las operaciones de creación no representan persistencia real de información.

La aplicación móvil y el servicio API se prueban de manera independiente; no existe integración funcional entre ambos dentro de este proyecto.

Las pruebas móviles requieren un dispositivo Android compatible, conexión USB autorizada, Appium activo y la aplicación de prueba instalada.
