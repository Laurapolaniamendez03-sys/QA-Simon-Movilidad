

\# Casos de prueba – QA Simón Movilidad



\## 1. Objetivo



Documentar los casos de prueba funcionales y de API diseñados para validar el comportamiento de la aplicación móvil My Demo App y los servicios de JSONPlaceholder.



Se incluyen escenarios positivos y negativos, con sus precondiciones, pasos, resultados esperados, prioridad y estado de automatización.



\## 2. Casos de prueba móviles



\### TC-MOV-01 – Inicio de sesión exitoso



\- \*\*Módulo:\*\* Login.

\- \*\*Descripción:\*\* Verificar que un usuario válido pueda iniciar sesión.

\- \*\*Precondiciones:\*\* Aplicación instalada y abierta; usuario válido disponible.

\- \*\*Pasos:\*\*

&#x20; 1. Abrir el menú lateral.

&#x20; 2. Seleccionar la opción Login.

&#x20; 3. Seleccionar un usuario válido.

&#x20; 4. Pulsar el botón de inicio de sesión.

&#x20; 5. Verificar que la sesión se haya iniciado.

\- \*\*Resultado esperado:\*\* El usuario accede correctamente y la opción Logout aparece en el menú.

\- \*\*Prioridad:\*\* Alta.

\- \*\*Automatización:\*\* Sí.

\- \*\*Referencia:\*\* `tests/test\_login.py`.



\### TC-MOV-02 – Inicio de sesión con usuario bloqueado



\- \*\*Módulo:\*\* Login.

\- \*\*Descripción:\*\* Validar el comportamiento cuando se intenta iniciar sesión con un usuario bloqueado.

\- \*\*Precondiciones:\*\* Aplicación abierta y usuario bloqueado disponible.

\- \*\*Pasos:\*\*

&#x20; 1. Abrir el menú lateral.

&#x20; 2. Seleccionar Login.

&#x20; 3. Seleccionar el usuario bloqueado.

&#x20; 4. Intentar iniciar sesión.

\- \*\*Resultado esperado:\*\* La aplicación muestra el mensaje: "Sorry this user has been locked out."

\- \*\*Prioridad:\*\* Alta.

\- \*\*Automatización:\*\* Sí.

\- \*\*Referencia:\*\* `tests/test\_login\_fallido.py`.



\### TC-MOV-03 – Navegación al detalle de un producto



\- \*\*Módulo:\*\* Catálogo.

\- \*\*Descripción:\*\* Verificar que sea posible abrir el detalle de un producto desde el catálogo.

\- \*\*Precondiciones:\*\* Aplicación abierta en el catálogo de productos.

\- \*\*Pasos:\*\*

&#x20; 1. Identificar el primer producto del catálogo.

&#x20; 2. Seleccionar el producto.

&#x20; 3. Consultar su nombre y precio.

\- \*\*Resultado esperado:\*\* Se muestra el detalle del producto con el nombre "Sauce Labs Backpack" y el precio "$ 29.99".

\- \*\*Prioridad:\*\* Alta.

\- \*\*Automatización:\*\* Sí.

\- \*\*Referencia:\*\* `tests/test\_detalle\_producto.py`.



\### TC-MOV-04 – Agregar un producto al carrito



\- \*\*Módulo:\*\* Carrito de compras.

\- \*\*Descripción:\*\* Validar que un producto pueda agregarse al carrito.

\- \*\*Precondiciones:\*\* Aplicación abierta y producto disponible en el catálogo.

\- \*\*Pasos:\*\*

&#x20; 1. Abrir el detalle de Sauce Labs Backpack.

&#x20; 2. Seleccionar la opción para agregar al carrito.

&#x20; 3. Abrir el carrito.

&#x20; 4. Verificar que el producto aparezca en el listado.

\- \*\*Resultado esperado:\*\* El producto seleccionado aparece correctamente en el carrito.

\- \*\*Prioridad:\*\* Alta.

\- \*\*Automatización:\*\* Sí.

\- \*\*Referencia:\*\* `tests/test\_carrito.py`.



\### TC-MOV-05 – Verificar cantidad del producto en el carrito



\- \*\*Módulo:\*\* Carrito de compras.

\- \*\*Descripción:\*\* Comprobar que la cantidad del producto y el contador del carrito reflejen la operación realizada.

\- \*\*Precondiciones:\*\* Producto agregado al carrito.

\- \*\*Pasos:\*\*

&#x20; 1. Abrir el carrito después de agregar el producto.

&#x20; 2. Consultar la cantidad del producto.

&#x20; 3. Consultar el contador del carrito.

\- \*\*Resultado esperado:\*\* La cantidad del producto y el contador del carrito muestran el valor esperado: 1.

\- \*\*Prioridad:\*\* Media.

\- \*\*Automatización:\*\* Sí.

\- \*\*Referencia:\*\* `tests/test\_carrito.py`.



\## 3. Casos de prueba de API



API utilizada: JSONPlaceholder.



\### TC-API-06 – Consulta de recurso mediante GET



\- \*\*Módulo:\*\* API.

\- \*\*Descripción:\*\* Verificar que la consulta de un recurso existente responda correctamente.

\- \*\*Precondiciones:\*\* Servicio JSONPlaceholder disponible.

\- \*\*Pasos:\*\*

&#x20; 1. Enviar una solicitud GET al endpoint `/posts/1`.

&#x20; 2. Consultar el código de respuesta HTTP.

\- \*\*Resultado esperado:\*\* El servicio responde con código HTTP 200.

\- \*\*Prioridad:\*\* Alta.

\- \*\*Automatización:\*\* Sí.

\- \*\*Referencia:\*\* `api\_tests/test\_api.py`, función `test\_consultar\_post`.



\### TC-API-07 – Validación de estructura y respuesta del GET



\- \*\*Módulo:\*\* API.

\- \*\*Descripción:\*\* Verificar el tipo de contenido, la estructura JSON y el tiempo de respuesta del recurso consultado.

\- \*\*Precondiciones:\*\* Servicio JSONPlaceholder disponible.

\- \*\*Pasos:\*\*

&#x20; 1. Enviar una solicitud GET al endpoint `/posts/1`.

&#x20; 2. Verificar el encabezado Content-Type.

&#x20; 3. Validar la estructura de la respuesta mediante JSON Schema.

&#x20; 4. Medir el tiempo de respuesta.

\- \*\*Resultado esperado:\*\*

&#x20; - El Content-Type corresponde a JSON.

&#x20; - La respuesta contiene los campos requeridos: `userId`, `id`, `title` y `body`.

&#x20; - La estructura cumple el esquema definido.

&#x20; - El tiempo de respuesta es inferior a 1.5 segundos.

\- \*\*Prioridad:\*\* Alta.

\- \*\*Automatización:\*\* Sí.

\- \*\*Referencia:\*\* `api\_tests/test\_api.py`, función `test\_consultar\_post`.



\### TC-API-08 – Creación de recurso mediante POST



\- \*\*Módulo:\*\* API.

\- \*\*Descripción:\*\* Validar la creación de un recurso utilizando datos dinámicos.

\- \*\*Precondiciones:\*\* Servicio JSONPlaceholder disponible.

\- \*\*Pasos:\*\*

&#x20; 1. Generar un identificador único para los datos de prueba.

&#x20; 2. Construir el cuerpo JSON de la solicitud.

&#x20; 3. Enviar una solicitud POST al endpoint `/posts`.

&#x20; 4. Verificar el código de respuesta y los datos retornados.

\- \*\*Resultado esperado:\*\*

&#x20; - El servicio responde con código HTTP 201.

&#x20; - La respuesta contiene un identificador.

&#x20; - Los campos `title`, `body` y `userId` coinciden con los datos enviados.

\- \*\*Prioridad:\*\* Alta.

\- \*\*Automatización:\*\* Sí.

\- \*\*Referencia:\*\* `api\_tests/test\_api.py`, función `test\_crear\_post`.



\### TC-API-09 – Consulta de un recurso inexistente



\- \*\*Módulo:\*\* API.

\- \*\*Descripción:\*\* Validar la respuesta del servicio ante una solicitud de un recurso que no existe.

\- \*\*Precondiciones:\*\* Servicio JSONPlaceholder disponible.

\- \*\*Pasos:\*\*

&#x20; 1. Enviar una solicitud GET a un endpoint inexistente.

&#x20; 2. Consultar el código de respuesta HTTP.

\- \*\*Resultado esperado:\*\* El servicio responde con código HTTP 404.

\- \*\*Prioridad:\*\* Media.

\- \*\*Automatización:\*\* Sí.

\- \*\*Referencia:\*\* `api\_tests/test\_api.py`, función `test\_recurso\_inexistente`.



\## 4. Consideraciones



\- Los nueve casos documentados tienen cobertura automatizada.

\- Algunos casos corresponden a diferentes validaciones realizadas dentro de una misma función de prueba. Por esta razón, nueve casos documentados no equivalen a nueve funciones automatizadas independientes.

\- Las pruebas móviles utilizan Appium, Python y Pytest.

\- Las pruebas de API utilizan Requests, Pytest y JSON Schema.

\- Los datos de prueba de la aplicación móvil se encuentran separados en `test\_data.json`.

\- La URL base de la API se configura mediante variables de entorno y el archivo `.env`.



