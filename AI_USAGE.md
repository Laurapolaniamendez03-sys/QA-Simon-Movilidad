# Uso de herramientas de inteligencia artificial

## 1. Herramienta utilizada

Durante el desarrollo de este proyecto se utilizó ChatGPT como herramienta de apoyo para el aprendizaje, la implementación, la depuración y la documentación de las pruebas automatizadas.

La inteligencia artificial se utilizó como recurso de consulta y orientación técnica. Las instrucciones y propuestas de código se revisaron y ejecutaron durante el desarrollo, verificando los resultados obtenidos en el entorno local.

## 2. Actividades en las que se utilizó

### Configuración del entorno

- Orientación para instalar y configurar Python, Appium, Node.js y UiAutomator2.

- Configuración de la conexión entre Appium y el dispositivo Android.

- Identificación y solución de problemas de comunicación con el dispositivo.

### Desarrollo de la automatización móvil

- Explicación de los conceptos de Appium y Pytest.

- Orientación para identificar elementos de la interfaz mediante selectores.

- Implementación de escenarios de inicio de sesión, navegación y carrito de compras.

- Organización del código mediante el patrón Page Object Model (POM).

- Uso de fixtures y esperas explícitas para mejorar la ejecución de las pruebas.

### Desarrollo de las pruebas de API

- Explicación del funcionamiento de las API REST y los métodos HTTP.

- Orientación para implementar solicitudes GET y POST utilizando Requests.

- Validación de códigos de respuesta y encabezados HTTP.

- Implementación de validaciones mediante JSON Schema.

- Configuración de variables de entorno y separación de datos de configuración.

### Depuración y documentación

- Análisis de errores presentados durante la ejecución de las pruebas.

- Orientación para corregir problemas de configuración y organización del proyecto.

- Apoyo en la elaboración de README.md y TEST\_CASES.md.

## 3. Ejemplos de prompts y resultados obtenidos

### Prompt 1. Organización de las pruebas móviles con Pytest

**Consulta realizada:**

"¿Cómo puedo organizar las pruebas automatizadas de una aplicación Android utilizando Appium, Python, Pytest y el patrón Page Object Model?"

**Resultado obtenido:**

Se obtuvo orientación para separar las responsabilidades de las pruebas y las páginas de la aplicación. Como resultado, se organizaron los archivos de automatización en las carpetas `tests` y `pages`, se implementaron clases para gestionar las pantallas y se utilizaron fixtures para configurar el controlador de Appium.

Esta organización permitió desarrollar y ejecutar pruebas de inicio de sesión, navegación al detalle de productos y operaciones del carrito.

### Prompt 2. Validación de respuestas de una API

**Consulta realizada:**

"¿Cómo puedo validar una respuesta GET de una API REST utilizando Requests, Pytest y JSON Schema, incluyendo el código HTTP, el encabezado Content-Type y el tiempo de respuesta?"

**Resultado obtenido:**

Se obtuvo orientación para implementar una solicitud GET y validar el código de respuesta, el tipo de contenido y la estructura de los datos mediante JSON Schema. También se incorporó una comprobación del tiempo de respuesta inferior a 1.5 segundos.

Estas orientaciones se aplicaron en la función `test\_consultar\_post` del archivo `api\_tests/test\_api.py`.

## 4. Errores y correcciones durante el uso de IA

### Error 1. Propuesta inicial de ubicación de las fixtures

**Situación:**

Durante la organización inicial del proyecto se utilizó un archivo `conftest.py` dentro de la carpeta `tests` para las fixtures móviles. Al ejecutar todas las pruebas desde la raíz del proyecto, Pytest no encontraba la fixture `driver` en los casos correspondientes.

El error presentado fue:

`fixture 'driver' not found`

**Detección y corrección:**

Al analizar el error se identificó que las pruebas de API y las pruebas móviles estaban en carpetas diferentes y no compartían correctamente la configuración de las fixtures.

Se corrigió la organización creando un archivo `conftest.py` en la raíz del proyecto, donde quedaron disponibles las fixtures necesarias para la ejecución de las pruebas.

**Resultado:**

Pytest reconoció las fixtures y pudo ejecutar las pruebas móviles y de API desde la estructura organizada del proyecto.

### Error 2. Fallos intermitentes en las pruebas de inicio de sesión

**Situación:**

Durante una ejecución integrada, las pruebas de inicio de sesión presentaron errores `TimeoutException` al intentar localizar elementos del menú.

**Análisis y corrección:**

Se ejecutaron individualmente las pruebas de inicio de sesión y posteriormente se ejecutaron todas las pruebas móviles en conjunto.

Las pruebas pasaron en esas ejecuciones, lo que permitió identificar que el fallo inicial no era reproducible y podía estar relacionado con la sincronización o el estado de la aplicación durante la ejecución.

Se repitió la ejecución integrada para comprobar el resultado.

**Resultado:**

Las cuatro pruebas móviles finalizaron correctamente en la ejecución integrada posterior.

## 5. Validación del trabajo

Las propuestas de código y las instrucciones recibidas se revisaron y ejecutaron en el entorno local.

La validación se realizó mediante Pytest, comprobando los resultados de las pruebas móviles y de API.

En una ejecución integrada anterior se obtuvieron los siguientes resultados:

- 4 pruebas móviles aprobadas.

- 3 pruebas de API aprobadas.

- 7 pruebas aprobadas en total.

Posteriormente, después de ajustar la configuración de la URL de la API mediante variables de entorno, se ejecutaron nuevamente las tres pruebas de API y todas finalizaron correctamente:

- 3 pruebas de API aprobadas.

- 0 pruebas fallidas.

## 6. Consideraciones

ChatGPT se utilizó como herramienta de asistencia técnica y aprendizaje. Su uso no reemplazó la ejecución ni la validación de las pruebas en el entorno de desarrollo.

El proceso permitió reforzar conocimientos sobre automatización móvil, pruebas de API, programación en Python, depuración y buenas prácticas de QA.
