# Urban Routes - Automatización de Pruebas

## Descripción del proyecto

Este proyecto contiene pruebas automatizadas para la aplicación web Urban Routes utilizando Selenium WebDriver y Python.

El objetivo principal es validar el flujo completo de solicitud de un taxi, verificando que cada una de las funcionalidades críticas funcione correctamente desde la interfaz de usuario.

Las pruebas automatizan las siguientes acciones:

- Configuración de una ruta de origen y destino.
- Selección de la tarifa Comfort.
- Registro y validación del número de teléfono.
- Agregado de una tarjeta bancaria como método de pago.
- Escritura de instrucciones para el conductor.
- Solicitud de manta y pañuelos.
- Solicitud de dos helados.
- Solicitud de un taxi.
- Verificación de la información del conductor asignado.

Este proyecto forma parte del programa de formación en Quality Assurance (QA) y tiene como objetivo aplicar buenas prácticas de automatización de pruebas end-to-end.

---

## Tecnologías utilizadas

### Python

Lenguaje principal utilizado para desarrollar las pruebas automatizadas.

### Selenium WebDriver

Framework utilizado para interactuar con los elementos de la interfaz web y automatizar acciones del usuario.

### Pytest

Framework de pruebas utilizado para ejecutar los casos de prueba y validar los resultados esperados.

### ChromeDriver

Driver utilizado para controlar el navegador Google Chrome durante la ejecución de las pruebas.

### DevTools / Chrome Inspector

Herramienta utilizada para identificar y validar los localizadores de los elementos de la interfaz.

---

## Estructura del proyecto

```text
urban_routes_project/
│
├── main.py
├── data.py
├── README.md
│
└── tests
```

### Archivos principales

#### `main.py`

Contiene:

- La clase `UrbanRoutesPage`.
- Los localizadores de la página.
- Los métodos de interacción.
- Los casos de prueba automatizados.

#### `data.py`

Contiene los datos de prueba:

- URL de Urban Routes.
- Dirección de origen.
- Dirección de destino.
- Número telefónico.
- Datos de la tarjeta.
- Mensajes de prueba.

---

## Funcionalidades automatizadas

### Configuración de ruta

Verifica que las direcciones de origen y destino sean ingresadas correctamente.

### Selección de tarifa

Valida que el usuario pueda seleccionar la tarifa Comfort.

### Número telefónico

Comprueba que el sistema permita registrar y confirmar un número de teléfono.

### Método de pago

Valida el agregado de una tarjeta bancaria y la confirmación del método de pago.

### Comentario para el conductor

Verifica la correcta escritura y almacenamiento del mensaje enviado al conductor.

### Servicios adicionales

Comprueba la selección de:

- Manta y pañuelos.
- Dos helados.

### Solicitud del taxi

Valida que la orden pueda ser creada correctamente.

### Información del conductor

Verifica que la información del conductor asignado aparezca en pantalla una vez procesada la solicitud.

---

## Técnicas utilizadas

Durante el desarrollo del proyecto se aplicaron las siguientes técnicas:

- Page Object Model (POM).
- Localizadores mediante ID, XPath y CSS Selectors.
- Esperas explícitas usando WebDriverWait.
- Validaciones mediante Assertions.
- Automatización de formularios.
- Captura y procesamiento de respuestas de la aplicación.
- Manejo de ventanas modales.
- Validación de elementos dinámicos.

---

## Requisitos previos

Antes de ejecutar las pruebas es necesario tener instalado:

- Python 3.10 o superior
- Google Chrome
- ChromeDriver compatible con la versión del navegador
- Selenium
- Pytest

---

## Instalación

Clonar el repositorio:

```bash
git clone <url-del-repositorio>
```

Acceder al proyecto:

```bash
cd urban_routes_project
```

Instalar dependencias:

```bash
pip install selenium
pip install pytest
```

o

```bash
pip install -r requirements.txt
```

---

## Ejecución de las pruebas

Para ejecutar todas las pruebas:

```bash
pytest
```

Para obtener una salida más detallada:

```bash
pytest -v
```

Para ejecutar un archivo específico:

```bash
pytest main.py -v
```

---

## Resultados esperados

Al ejecutar correctamente las pruebas se debe obtener una salida similar a:

```text
=====================
collected X items

PASSED
PASSED
PASSED

=====================
X passed
=====================
```

---

## Autor

Sebastián Díaz

Ingeniero Electrónico y de Telecomunicaciones.
Estudiante de Quality Assurance Engineering (QA).

---

## Objetivo académico

Este proyecto fue desarrollado con fines educativos para practicar:

- Automatización de pruebas web.
- Diseño de casos de prueba.
- Uso de Selenium WebDriver.
- Validación de interfaces gráficas.
- Implementación del patrón Page Object Model.
- Buenas prácticas de aseguramiento de la calidad de software.
