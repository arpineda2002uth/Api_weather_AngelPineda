import requests   
import streamlit as st
import requests
import pandas as pd
import plotly.express as px

#Ejemplo de consulta del clima en Tegucigalpa

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 14.0723,
    "longitude": -87.1921,
    "current_weather": True
}

response = requests.get(url, params=params)
data = response.json()
print(data)

st.title("🌤️ Clima en Honduras")

ciudad = st.selectbox("Selecciona ciudad:", ["Tegucigalpa", "San Pedro Sula", "Santa Bárbara"])
coords = {
    "Tegucigalpa": (14.0723, -87.1921),
    "San Pedro Sula": (15.5, -88.0333),
    "Santa Bárbara": (14.9194, -88.2361)
}

lat, lon = coords[ciudad]

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": lat,
    "longitude": lon,
    "hourly":"temperature_2m,relativehumidity_2m,windspeed_10m",
    "current_weather": True
}

response = requests.get(url, params=params)
data = response.json()

if "current_weather" in data:
    st.metric("Temperatura (°C)", data["current_weather"]["temperature"])
    st.metric("Viento (km/h)", data["current_weather"]["windspeed"])
else:
    st.warning("No se recibió clima actual de la API")

if "hourly" in data:
    st.metric("Humedad (%)", data["hourly"]["relativehumidity_2m"][0])
else: 
    st.warning("No se recibió horario actual de la API")

horas = data["hourly"]["time"][:24]
temps = data["hourly"]["temperature_2m"][:24]
df = pd.DataFrame({"Hora": horas, "Temperatura":temps})
st.write(df)

fig = px.line(df, x="Hora", y="Temperatura", title="Pronóstico de Temperatura (24h)")
st.plotly_chart(fig)
