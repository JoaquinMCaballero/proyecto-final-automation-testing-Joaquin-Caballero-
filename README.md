# Automatizacion QA - Saucedemo

Suite de pruebas automatizadas desarrollada en Python para validar flujos web de interfaz (UI) y servicios de API REST, aplicando el patrón **Page Object Model (POM)**, lectura de datos externos en JSON y generación de reportes HTML.

## Propósito del proyecto

El objetivo de este proyecto es verificar de forma repetible y automatizada el comportamiento funcional de una aplicación web y sus endpoints asociados, reduciendo la verificación manual repetitiva y facilitando la detección temprana de regresiones.

## Tecnologias usadas
- **Lenguaje:** Python 3.x
- **Framework de pruebas:** `pytest==8.4.1`
- **Automatización web (UI):** `selenium==4.49.0` (Selenium Manager integrado para gestión de drivers)
- **Pruebas de API:** `requests`
- **Reportes de ejecución:** `pytest-html==4.2.0`
- **Control de versiones:** Git / GitHub

## Estructura del proyecto
```text
proyecto-final-automation-testing-Joaquin-Caballero-/
├── data/                  # Archivos de datos de prueba (ej. JSON, csv)
├── logs                   # Registros de ejecución y trazas de depuración 
├── pages/                 # Page Object Model (localizadores y acciones por página)
├── reports/               # Reportes HTML generados tras la ejecución 
├── tests/                 # Casos de prueba con Pytest (UI y/o API)
├── utils/                 # Funciones auxiliares (logger y reader)
├── conftest.py            # Fixtures globales y hooks de configuración de Pytest 
├── requirements.txt       # Dependencias del proyecto
└── README.md              # Documentación del proyecto
```

## Instalacion

Instalar las dependencias:
    ```python
    pip install -r requirements.txt
    ```

## Ejecucion   
    ```python
    python -m pytest -v 
    ```

## ¿Cómo interpretar los reportes generados?
Al finalizar una ejecución con `pytest-html`, abre el archivo `.html` generado en cualquier navegador web:

1. **Resumen superior (*Summary*):** muestra el tiempo total de ejecución y el conteo de pruebas según su estado:
   * **Passed:** el caso cumplió todas sus aserciones.
   * **Failed:** falló una aserción o ocurrió una excepción; revisa el detalle del error para identificar si es un defecto de la aplicación, un cambio de UI/localizador o un problema en el test.
   * **Skipped / XFailed / Error:** pruebas omitidas, fallos esperados o errores de configuración/entorno.
2. **Detalle por caso de prueba:** al desplegar una prueba fallida o con incidencias, revisa el *traceback* y los logs/capturas (si     están configurados) para localizar la línea exacta y el motivo del fallo.