

\# Uso de herramientas de inteligencia artificial



\## 1. Herramienta utilizada



Durante el desarrollo de este proyecto se utilizó ChatGPT como herramienta de apoyo para el aprendizaje, la implementación, la depuración y la documentación de las pruebas automatizadas.



La inteligencia artificial se utilizó como recurso de consulta y orientación técnica. Las instrucciones se revisaron y ejecutaron durante el desarrollo, verificando los resultados obtenidos en el entorno local.



\## 2. Actividades en las que se utilizó



\### Configuración del entorno



\- Orientación para instalar y configurar Python, Appium, Node.js y UiAutomator2.

\- Configuración de la conexión entre Appium y el dispositivo Android.

\- Identificación y solución de problemas de comunicación con el dispositivo.



\### Desarrollo de la automatización móvil



\- Explicación de los conceptos de Appium y Pytest.

\- Orientación para identificar elementos de la interfaz mediante selectores.

\- Implementación de escenarios de inicio de sesión, navegación y carrito de compras.

\- Organización del código mediante el patrón Page Object Model (POM).

\- Uso de fixtures y esperas explícitas para mejorar la ejecución de las pruebas.



\### Desarrollo de las pruebas de API



\- Explicación del funcionamiento de las API REST y los métodos HTTP.

\- Orientación para implementar solicitudes GET y POST utilizando Requests.

\- Validación de códigos de respuesta y encabezados HTTP.

\- Implementación de validaciones mediante JSON Schema.

\- Configuración de variables de entorno y separación de datos de configuración.



\### Depuración y documentación



\- Análisis de errores presentados durante la ejecución de las pruebas.

\- Orientación para corregir problemas de configuración y organización del proyecto.

\- Apoyo en la elaboración de README.md y TEST\_CASES.md.



\## 3. Ejemplos de consultas realizadas



Los siguientes ejemplos representan consultas realizadas durante el proceso de desarrollo:



\- ¿Cómo configurar Appium para automatizar una aplicación Android desde Python?

\- ¿Cómo identificar los elementos de una pantalla utilizando UiAutomator2?

\- ¿Cómo implementar el patrón Page Object Model en un proyecto con Pytest?

\- ¿Cómo validar una respuesta GET y una solicitud POST utilizando Requests?

\- ¿Cómo utilizar JSON Schema para validar la estructura de una respuesta JSON?

\- ¿Por qué Pytest no encuentra una fixture cuando ejecuto las pruebas desde la raíz del proyecto?



\## 4. Errores encontrados y correcciones



\### Error 1. Pytest no encontraba las fixtures móviles



\*\*Situación:\*\*



Al ejecutar todas las pruebas desde la raíz del proyecto, las pruebas de API se ejecutaban correctamente, pero las pruebas móviles presentaban el error:



`fixture 'driver' not found`



\*\*Análisis y corrección:\*\*



El archivo `conftest.py` que contenía las fixtures móviles estaba ubicado dentro de la carpeta `tests`. Por esta razón, las pruebas ubicadas en `api\_tests` no podían acceder a esas fixtures.



Se creó un archivo `conftest.py` en la raíz del proyecto para proporcionar las fixtures compartidas a ambas carpetas.



\*\*Resultado:\*\* Pytest reconoció las fixtures y pudo recopilar las siete pruebas.



\### Error 2. Fallos intermitentes en las pruebas de inicio de sesión



\*\*Situación:\*\*



Durante una ejecución integrada, las pruebas de inicio de sesión presentaron errores `TimeoutException` al intentar localizar elementos del menú.



\*\*Análisis y corrección:\*\*



Se ejecutaron individualmente las pruebas de inicio de sesión y posteriormente se ejecutaron todas las pruebas móviles en conjunto.



Las pruebas pasaron en esas ejecuciones, lo que permitió identificar que el fallo inicial no era reproducible y podía estar relacionado con la sincronización o el estado de la aplicación durante la ejecución.



Se repitió la ejecución integrada para comprobar el resultado.



\*\*Resultado:\*\* Las siete pruebas finalizaron correctamente en la última ejecución integrada.



\## 5. Validación del trabajo



Las propuestas de código y las instrucciones recibidas se revisaron y ejecutaron en el entorno local.



La validación se realizó mediante Pytest, comprobando los resultados de las pruebas móviles y de API.



La última ejecución integrada reportó:



\- 4 pruebas móviles aprobadas.

\- 3 pruebas de API aprobadas.

\- 7 pruebas aprobadas en total.



\## 6. Consideraciones



ChatGPT se utilizó como herramienta de asistencia técnica y aprendizaje. Su uso no reemplazó la ejecución ni la validación de las pruebas en el entorno de desarrollo.



El proceso permitió reforzar conocimientos sobre automatización móvil, pruebas de API, programación en Python, depuración y buenas prácticas de QA.



