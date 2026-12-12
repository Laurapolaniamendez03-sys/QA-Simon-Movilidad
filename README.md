# 

# \# Proyecto de Automatización QA – Simón Movilidad

# 

# \## 1. Descripción

# 

# Proyecto de automatización de pruebas funcionales para una aplicación móvil Android y de pruebas de servicios API REST.

# 

# El objetivo es validar funcionalidades principales de una aplicación de comercio electrónico mediante pruebas automatizadas, aplicando buenas prácticas de organización, reutilización de código y validación de resultados.

# 

# El proyecto utiliza Sauce Labs My Demo App como aplicación móvil de prueba y JSONPlaceholder como servicio API independiente.

# 

# \## 2. Tecnologías utilizadas

# 

# | Tecnología | Uso |

# |---|---|

# | Python | Lenguaje de programación |

# | Pytest | Ejecución y organización de pruebas |

# | Appium | Automatización de la aplicación Android |

# | UiAutomator2 | Interacción con el dispositivo Android |

# | Appium-Python-Client | Comunicación entre Python y Appium |

# | Requests | Envío de solicitudes HTTP |

# | JSON Schema | Validación de estructuras JSON |

# | python-dotenv | Lectura de variables de entorno |

# | Android Debug Bridge (ADB) | Comunicación con el dispositivo Android |

# 

# \## 3. Estructura del proyecto

# 

# ```text

# QA-Simon-Movilidad/

# │

# ├── api\_tests/

# │   ├── \_\_init\_\_.py

# │   ├── conftest.py

# │   └── test\_api.py

# │

# ├── pages/

# │   ├── \_\_init\_\_.py

# │   ├── cart\_page.py

# │   ├── login\_page.py

# │   └── product\_page.py

# │

# ├── tests/

# │   ├── test\_carrito.py

# │   ├── test\_detalle\_producto.py

# │   ├── test\_login.py

# │   └── test\_login\_fallido.py

# │

# ├── evidencias/

# │   └── carrito.png

# │

# ├── .env.example

# ├── .gitignore

# ├── AI\_USAGE.md

# ├── conftest.py

# ├── README.md

# ├── TEST\_CASES.md

# └── test\_data.json

# ```

# 

# \## 4. Requisitos previos

# 

# Antes de ejecutar el proyecto, se requiere:

# 

# \- Python 3.14 o compatible.

# \- Node.js y npm.

# \- Appium Server.

# \- Driver UiAutomator2 de Appium.

# \- Dispositivo Android físico o emulador configurado.

# \- Depuración USB habilitada si se utiliza un dispositivo físico.

# \- ADB instalado y disponible.

# \- Sauce Labs My Demo App instalada en el dispositivo.

# 

# Para las pruebas de API se necesita conexión a internet.

# 

# \## 5. Instalación y configuración

# 

# \### 5.1. Instalar dependencias de Python

# 

# Ejecutar en la terminal:

# 

# ```bash

# python -m pip install pytest Appium-Python-Client requests jsonschema python-dotenv

# ```

# 

# \### 5.2. Configurar Appium

# 

# Instalar Appium mediante npm:

# 

# ```bash

# npm install -g appium

# ```

# 

# Instalar el driver UiAutomator2:

# 

# ```bash

# appium driver install uiautomator2

# ```

# 

# Iniciar el servidor:

# 

# ```bash

# appium

# ```

# 

# Mantener el servidor activo durante la ejecución de las pruebas móviles.

# 

# \### 5.3. Configurar variables de entorno

# 

# Crear un archivo `.env` en la raíz del proyecto tomando como referencia `.env.example`.

# 

# Contenido:

# 

# ```env

# BASE\_URL=https://jsonplaceholder.typicode.com

# ```

# 

# Este archivo contiene la URL base utilizada por las pruebas de API.

# 

# El archivo `.env` está excluido del control de versiones mediante `.gitignore`.

# 

# \### 5.4. Configurar el dispositivo Android

# 

# 1\. Habilitar las opciones de desarrollador.

# 2\. Activar la depuración USB.

# 3\. Conectar el dispositivo al computador.

# 4\. Verificar la conexión mediante:

# 

# ```bash

# adb devices

# ```

# 

# El dispositivo debe aparecer en la lista de dispositivos conectados.

# 

# \## 6. Ejecución de las pruebas

# 

# Ejecutar los comandos desde la raíz del proyecto.

# 

# \### 6.1. Ejecutar todas las pruebas

# 

# ```bash

# python -m pytest -v

# ```

# 

# \### 6.2. Ejecutar solamente las pruebas móviles

# 

# ```bash

# python -m pytest tests -v

# ```

# 

# \### 6.3. Ejecutar solamente las pruebas de API

# 

# ```bash

# python -m pytest api\_tests -v

# ```

# 

# \### 6.4. Ejecutar una prueba específica

# 

# Ejemplo:

# 

# ```bash

# python -m pytest tests/test\_login.py -v

# ```

# 

# \## 7. Organización y buenas prácticas

# 

# \### Automatización móvil

# 

# Se utiliza el patrón Page Object Model (POM) para separar los elementos y acciones de cada pantalla de los casos de prueba.

# 

# Las clases de página se encuentran en `pages/`:

# 

# \- `LoginPage`: acciones relacionadas con el inicio de sesión.

# \- `ProductPage`: navegación y acciones sobre productos.

# \- `CartPage`: operaciones y validaciones del carrito.

# 

# Las pruebas se encuentran en `tests/` y utilizan fixtures de Pytest para inicializar y cerrar las sesiones de Appium.

# 

# Se emplean selectores por Accessibility ID y resource-id, junto con esperas explícitas para mejorar la estabilidad de las interacciones.

# 

# \### Automatización API

# 

# Las pruebas se encuentran en `api\_tests/` y utilizan Requests para enviar solicitudes HTTP.

# 

# Se validan:

# 

# \- Códigos de respuesta HTTP.

# \- Encabezados Content-Type.

# \- Estructura de respuestas mediante JSON Schema.

# \- Creación de recursos con datos dinámicos.

# \- Tiempo de respuesta de una consulta GET.

# 

# La configuración de la URL base se obtiene desde variables de entorno.

# 

# \### Datos de prueba

# 

# Los datos utilizados en las pruebas móviles están separados en `test\_data.json`, facilitando su mantenimiento y reutilización.

# 

# \## 8. Resultados de ejecución

# 

# En la última ejecución integrada se obtuvieron los siguientes resultados:

# 

# | Módulo | Pruebas aprobadas |

# |---|---:|

# | Automatización móvil | 4 |

# | Automatización API | 3 |

# | \*\*Total\*\* | \*\*7\*\* |

# 

# Resultado: \*\*7 pruebas aprobadas de 7 ejecutadas\*\*.

# 

# Para reproducir estos resultados es necesario contar con el dispositivo Android conectado, Appium activo y la configuración correspondiente.

# 

# \## 9. Documentación adicional

# 

# \- `TEST\_CASES.md`: descripción de los escenarios de prueba, precondiciones, pasos, resultados esperados y prioridades.

# \- `AI\_USAGE.md`: documentación del uso de herramientas de inteligencia artificial durante el desarrollo del proyecto.

# 

# \## 10. Consideraciones

# 

# JSONPlaceholder es un servicio de prueba que simula operaciones sobre recursos REST. Las operaciones de creación no representan persistencia real de información.

# 

# La aplicación móvil y el servicio API se prueban de manera independiente; no existe integración funcional entre ambos dentro de este proyecto.



