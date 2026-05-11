import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import time

# Configuración de página
st.set_page_config(page_title="BTC Live Predictor", page_icon="📈", layout="wide")
st.title(" Bitcoin Live Predictor Dashboard")

# Contenedores para actualizar en tiempo real
col1, col2, col3 = st.columns(3)
metrica_precio = col1.empty()
metrica_prob = col2.empty()
metrica_accion = col3.empty()

grafico_placeholder = st.empty()

def load_data():
    try:
        return pd.read_csv("streaming_data.csv")
    except Exception:
        return pd.DataFrame(columns=['time', 'price', 'prob', 'pred'])

# Bucle infinito para actualizar la app
while True:
    df = load_data()
    
    if not df.empty:
        ultimo = df.iloc[-1]
        
        # Actualizar KPIs
        metrica_precio.metric("Último Precio (USDT)", f"${ultimo['price']:.2f}")
        metrica_prob.metric("Probabilidad de Subida", f"{ultimo['prob']*100:.1f}%")
        
        accion = "🟢 COMPRA" if ultimo['pred'] == 1 else "🔴 VENTA"
        metrica_accion.metric("Decisión del Modelo", accion)
        
        # Crear gráfico con Plotly
        fig = go.Figure()
        
        # Línea de precio
        fig.add_trace(go.Scatter(
            x=df['time'], y=df['price'], 
            mode='lines', name='Precio', 
            line=dict(color='gray', width=2)
        ))
        
        # Puntos de Compra (Subida)
        sube = df[df['pred'] == 1]
        fig.add_trace(go.Scatter(
            x=sube['time'], y=sube['price'],
            mode='markers', name='Predicción Subida',
            marker=dict(color='green', size=12, symbol='triangle-up')
        ))
        
        # Puntos de Venta (Bajada)
        baja = df[df['pred'] == 0]
        fig.add_trace(go.Scatter(
            x=baja['time'], y=baja['price'],
            mode='markers', name='Predicción Bajada',
            marker=dict(color='red', size=12, symbol='triangle-down')
        ))
        
        fig.update_layout(
            title="Evolución en Tiempo Real y Señales del Modelo",
            xaxis_title="Tiempo",
            yaxis_title="Precio BTC/USDT",
            template="plotly_dark",
            height=500
        )
        
        # SOLUCIÓN AQUÍ: Se añade una 'key' única para evitar el cuelgue, 
        # y se usa width="stretch" en lugar de use_container_width
        grafico_placeholder.plotly_chart(
            fig, 
            width="stretch", 
            key=f"plot_{time.time()}"
        )
        
    time.sleep(1.5) # Pausa antes del siguiente refresco