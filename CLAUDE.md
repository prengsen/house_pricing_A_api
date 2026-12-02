# CLAUDE.md — house_pricing_A_api

API en FastAPI para generar predicciones en línea de `SalePrice` (Kaggle House Prices, Ames) con el modelo champion del proyecto de entrenamiento.

## Reglas de trabajo con el usuario

- Trabajar en español.
- Si algo no está claro, preguntar; no asumir. Hacer solo lo que se pide ("no hagas nada más").
- Git: autor del repo `Preng Biba <prengsen@galileo.edu>` (configurar con `git config --local`). Mensajes de commit en español.
- Antes de cualquier `git push` o `gh repo create`, preguntar a qué cuenta de GitHub subir. `gh` tiene dos cuentas: `prengsen` (la usada para estos proyectos) y `prengsenScilambda`; verificar con `gh auth status` cuál está activa. El llavero de macOS guarda credenciales de `prengsenScilambda`: configurar en el repo `credential.https://github.com.helper` vacío seguido de `!gh auth git-credential` (como en house_pricing_A) para que git use la cuenta activa de `gh`.
- Hacer commit o push solo cuando el usuario lo pida.

## Proyecto de origen: house_pricing_A

- Carpeta hermana: `../house_pricing_A` (Cookiecutter Data Science v2, paquete `house_pricing_a`, conda env `env_house_pricing_a`, Python 3.11). Repo: https://github.com/prengsen/house_pricing_A
- Target: el modelo predice `log1p(SalePrice)`; se revierte con `expm1`.
- Entrada: 30 features crudas listadas en `../house_pricing_A/pipeline_config.yaml` (`MODEL_FEATURES`): 10 continuas, 10 discretas y 10 categóricas. Pueden venir con faltantes; el pipeline los imputa.
- Modelo champion: Gradient Boosting (lr=0.03, max_depth=4, n_estimators=600), RMSE real en validación 27,015, NRMSE 0.0380. Pipeline completo de feature-engine (imputación, codificación ordinal, winsorización, Yeo-Johnson, escalado) + modelo.
- Dónde está el modelo en el proyecto de origen:
  - MLflow: `models:/house_pricing_a@champion` (backend `sqlite:///../house_pricing_A/mlflow.db`, artefactos en `../house_pricing_A/mlruns/`). Challengers: `@challenger_1` (Random Forest) y `@challenger_2` (Ridge).
  - Archivos: `../house_pricing_A/models/modelo_ganador.joblib` (predice en log) y `../house_pricing_A/models/pipeline_inferencia.joblib` (`InferencePipeline`: selecciona `MODEL_FEATURES`, predice y aplica `expm1`; devuelve dólares).
- Cargar el modelo con `mlflow.sklearn`, no con `mlflow.pyfunc`: pyfunc valida la firma y falla con faltantes en columnas que en entrenamiento eran enteras.
- Los objetos serializados usan clases del paquete `house_pricing_a` (`house_pricing_a.features.SkewedYeoJohnsonTransformer`, `house_pricing_a.modeling.predict.InferencePipeline`): ese paquete debe estar instalado donde corra el API.

## Decisiones tomadas (2026-11-24)

- Framework: FastAPI, servido con uvicorn.
- Modelo: copia dentro de este repo en `models/`; el API no depende de MLflow en ejecución. Pendiente decidir qué artefacto copiar (el champion desde MLflow o `pipeline_inferencia.joblib`) y su formato.
- Extras elegidos: solo README. No se pidieron Dockerfile, tests ni entorno propio; no agregarlos sin preguntar.

## Estructura

```
app/
├── main.py                 # Instancia de FastAPI y registro de rutas
├── api/routes/health.py    # Estado del servicio y del modelo cargado
├── api/routes/predict.py   # Predicción de SalePrice
├── core/config.py          # Rutas del modelo, versión y metadatos
├── schemas/prediction.py   # Esquemas Pydantic de entrada y salida
└── services/model.py       # Carga del modelo y predicción
models/                     # Copia del modelo champion
```

Rutas: reciben la solicitud y delegan. Esquemas: contrato de datos. Servicios: cargan el modelo una sola vez al iniciar y predicen. Configuración: centralizada en `core`.

## Estado actual

- Estructura creada; cada módulo solo tiene su docstring, sin código del servicio.
- `models/` vacía (solo `.gitkeep`).
- Git: `git init` en rama `main`, sin commits y sin remoto.

## Pendiente (preguntar al usuario antes de decidir)

- Entorno e instalación de dependencias (fastapi, uvicorn, scikit-learn, feature-engine, el paquete `house_pricing_a`).
- Qué artefacto del modelo copiar a `models/` y cómo.
- Esquemas de entrada y salida, endpoints concretos e implementación.
- Primer commit y creación del repo en GitHub (cuenta y visibilidad).
