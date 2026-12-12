# Casos de prueba – QA Simón Movilidad

## 1. Objetivo

Documentar los casos de prueba funcionales y de API diseñados para validar el comportamiento de la aplicación móvil My Demo App y los servicios de JSONPlaceholder.

Se incluyen escenarios positivos y negativos, con sus precondiciones, pasos, resultados esperados, prioridad y estado de automatización.

## 2. Casos de prueba móviles

| ID | Título | Precondiciones | Pasos | Resultado esperado | Prioridad | Automatizado |

|---|---|---|---|---|---|---|

| TC-MOV-01 | Inicio de sesión exitoso | Aplicación instalada y abierta; usuario válido disponible. | 1. Abrir el menú lateral. 2. Seleccionar Login. 3. Seleccionar un usuario válido. 4. Pulsar el botón de inicio de sesión. 5. Verificar el acceso. | El usuario inicia sesión correctamente y aparece la opción Logout en el menú. | Alta | Sí. `tests/test_login.py` |

| TC-MOV-02 | Inicio de sesión con usuario bloqueado | Aplicación abierta y usuario bloqueado disponible. | 1. Abrir el menú lateral. 2. Seleccionar Login. 3. Seleccionar el usuario bloqueado. 4. Intentar iniciar sesión. | La aplicación muestra el mensaje: "Sorry this user has been locked out." | Alta | Sí. `tests/test_login_fallido.py` |

| TC-MOV-03 | Navegación al detalle de un producto | Aplicación abierta en el catálogo de productos. | 1. Identificar el primer producto del catálogo. 2. Seleccionarlo. 3. Consultar su nombre y precio. | Se muestra el detalle del producto Sauce Labs Backpack con el precio $29.99. | Alta | Sí. `tests/test_detalle_producto.py` |

| TC-MOV-04 | Agregar un producto al carrito | Aplicación abierta y producto disponible en el catálogo. | 1. Abrir el detalle de Sauce Labs Backpack. 2. Seleccionar la opción para agregar al carrito. 3. Abrir el carrito. 4. Verificar que el producto aparezca en el listado. | El producto seleccionado aparece correctamente en el carrito. | Alta | Sí. `tests/test_carrito.py` |

| TC-MOV-05 | Verificar cantidad del producto en el carrito | Producto agregado al carrito. | 1. Abrir el carrito después de agregar el producto. 2. Consultar la cantidad del producto. 3. Consultar el contador del carrito. | La cantidad del producto y el contador del carrito muestran el valor esperado: 1. | Media | Sí. `tests/test_carrito.py` |

## 3. Casos de prueba de API

API utilizada: JSONPlaceholder.

| ID | Título | Precondiciones | Pasos | Resultado esperado | Prioridad | Automatizado |

|---|---|---|---|---|---|---|

| TC-API-06 | Consulta de recurso mediante GET | Servicio JSONPlaceholder disponible. | 1. Enviar una solicitud GET al endpoint `/posts/1`. 2. Consultar el código de respuesta HTTP. | El servicio responde con código HTTP 200. | Alta | Sí. `api_tests/test_api.py`, función `test_consultar_post`. |

| TC-API-07 | Validación de estructura y respuesta del GET | Servicio JSONPlaceholder disponible. | 1. Enviar una solicitud GET a `/posts/1`. 2. Verificar el encabezado Content-Type. 3. Validar la estructura mediante JSON Schema. 4. Medir el tiempo de respuesta. | El Content-Type corresponde a JSON; la respuesta contiene `userId`, `id`, `title` y `body`; cumple el esquema definido y el tiempo de respuesta es inferior a 1.5 segundos. | Alta | Sí. `api_tests/test_api.py`, función `test_consultar_post`. |

| TC-API-08 | Creación de recurso mediante POST | Servicio JSONPlaceholder disponible. | 1. Generar un identificador único para los datos de prueba. 2. Construir el cuerpo JSON. 3. Enviar una solicitud POST a `/posts`. 4. Verificar el código de respuesta y los datos retornados. | El servicio responde con código HTTP 201, devuelve un identificador y los campos `title`, `body` y `userId` coinciden con los datos enviados. | Alta | Sí. `api_tests/test_api.py`, función `test_crear_post`. |

| TC-API-09 | Consulta de un recurso inexistente | Servicio JSONPlaceholder disponible. | 1. Enviar una solicitud GET a un endpoint inexistente. 2. Consultar el código de respuesta HTTP. | El servicio responde con código HTTP 404. | Media | Sí. `api_tests/test_api.py`, función `test_recurso_inexistente`. |

## 4. Justificación de prioridades

Los casos de prioridad alta validan funcionalidades esenciales para el funcionamiento de la aplicación y la comunicación con los servicios: autenticación, consulta de productos, carrito y operaciones principales de la API. Un fallo en estos procesos puede impedir que el usuario complete tareas importantes o que el sistema entregue información correcta. Los casos de prioridad media verifican comportamientos complementarios, como la actualización de cantidades y el manejo de recursos inexistentes, que también son importantes para comprobar la consistencia y el manejo de errores.

## 5. Consideraciones

- Se documentan nueve casos de prueba: cinco móviles y cuatro de API.

- Los nueve casos tienen cobertura automatizada.

- Algunos casos corresponden a diferentes validaciones realizadas dentro de una misma función de prueba. Por esta razón, nueve casos documentados no equivalen a nueve funciones automatizadas independientes.

- Las pruebas móviles utilizan Appium, Python y Pytest.

- Las pruebas de API utilizan Requests, Pytest y JSON Schema.

- Los datos de prueba de la aplicación móvil se encuentran separados en `test_data.json`.

- La URL base de la API se configura mediante variables de entorno y el archivo `.env`.
