import streamlit as st

from load_weather import load_weather, clear_weather_cache
from streamlit_effects import snow

st.title("🌤️ Weather Lookup")

city = st.text_input("Enter a city name:", placeholder="e.g. London")

col_refresh, _ = st.columns([1, 4])
with col_refresh:
    if st.button("🔄 Refresh"):
        clear_weather_cache()
        st.rerun()

if city:
    df = load_weather(city)
    if df is None or df.empty:
        st.error(f"Could not fetch weather for '{city}'. Check the city name or API key.")
    else:
        row = df.iloc[0]
        st.success(f"**{row['name']}**: {row['description']} 🌤️")

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Temperature", f"{row['temp']}°C")
        col2.metric("Humidity", f"{row['humidity']}%")
        col3.metric("Pressure", f"{row['pressure']} hPa")
        col4.metric("Wind", f"{row['wind_speed']} m/s")

        # Easter egg: snow effect if it's actually snowing
        if "snow" in str(row["description"]).lower():
            snow(intensity="heavy")

        st.dataframe(df, use_container_width=True)