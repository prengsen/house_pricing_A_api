# House Pricing A — API de predicción

Servicio FastAPI que genera predicciones de `SalePrice` en línea con el modelo champion del proyecto [house_pricing_A](https://github.com/prengsen/house_pricing_A): pipeline de ingeniería de características + modelo, que recibe datos crudos de una vivienda y devuelve el precio en dólares.

> Estado: estructura inicial. Los módulos contienen solo su descripción; el código del servicio y la copia del modelo están pendientes.

## Estructura

```
house_pricing_A_api/
├── app/
│   ├── main.py              # Instancia de FastAPI y registro de rutas
│   ├── api/
│   │   └── routes/
│   │       ├── health.py    # Estado del servicio y del modelo cargado
│   │       └── predict.py   # Predicción de SalePrice
│   ├── core/
│   │   └── config.py        # Rutas del modelo, versión y metadatos
│   ├── schemas/
│   │   └── prediction.py    # Esquemas Pydantic de entrada y salida
│   └── services/
│       └── model.py         # Carga del modelo y generación de predicciones
├── models/                  # Copia del modelo champion exportado desde house_pricing_A
├── .gitignore
└── README.md
```

| Carpeta | Responsabilidad |
|---|---|
| `app/api/routes` | Endpoints HTTP; solo reciben la solicitud, delegan y responden |
| `app/schemas` | Contrato de datos: validación de la entrada y forma de la respuesta |
| `app/services` | Carga única del modelo al iniciar y lógica de predicción |
| `app/core` | Configuración centralizada |
| `models` | Artefacto del modelo que sirve el API, independiente de MLflow |

## Modelo

El API usa una copia del modelo dentro del repositorio, sin depender de MLflow en ejecución. El modelo proviene de la versión `@champion` del registro `house_pricing_a` del proyecto de entrenamiento y se guarda en `models/`.

El pipeline serializado usa clases del paquete `house_pricing_a` (`SkewedYeoJohnsonTransformer`, `InferencePipeline`), por lo que ese paquete debe estar instalado en el entorno del API para cargarlo.

## Instalación

Pendiente: dependencias y entorno.

## Ejecución

Una vez implementado `app/main.py`, desde la raíz del repositorio:

```bash
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000
- Documentación interactiva (Swagger): http://127.0.0.1:8000/docs

## Uso

Pendiente: ejemplos de solicitud y respuesta cuando estén definidos los esquemas.
