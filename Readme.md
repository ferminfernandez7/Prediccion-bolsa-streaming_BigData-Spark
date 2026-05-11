# BTC Live Predictor: Spark Streaming & ML

## Descripción
Proyecto de **procesamiento de datos en tiempo real** que utiliza Apache Spark y Regresión Logística para predecir la tendencia del precio de Bitcoin (BTC/USDT). El sistema captura datos en vivo desde Binance, los procesa mediante streaming y visualiza las predicciones en un dashboard interactivo.

## Contenido
- `Notebook_final.ipynb` — Notebook principal con el entrenamiento del modelo de Regresión Logística desde cero y la lógica de Spark Streaming.
- `bridgeStreaming.py` — Script que actúa como puente (socket server) conectando la API de Binance con Spark.
- `app.py` — Dashboard desarrollado en Streamlit para visualizar el precio y las señales de compra/venta en tiempo real.
- `instrucciones.txt` — Guía detallada con los pasos para la correcta ejecución del flujo de datos.
- `image.png` — Captura de referencia para la ejecución en terminal dedicada.

## Instrucciones de Ejecución
Para que el sistema funcione, es imprescindible seguir este orden:
1. **Bridge**: Ejecutar `bridgeStreaming.py` usando la opción *"Run Python File in Dedicated Terminal"* para abrir el socket.
2. **Spark**: Ejecutar las celdas del apartado 9 en `Notebook_final.ipynb` para procesar el streaming.
3. **Dashboard**: Lanzar la interfaz con el comando `streamlit run app.py`.

## Tecnologías
`Apache Spark` · `Spark Streaming` · `Machine Learning` · `Logistic Regression` · `Python` · `Streamlit` · `Websockets`