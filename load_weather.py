"""
cached weather loader for the Weather page.
No database needed, weather is time-sensitive, so cached.
"""

import streamlit as st

from fetch_weather import fetch_city


@st.cache_data(ttl=600)   # cache for 10 minutes
def load_weather(city: str):
    """Return a tidy DataFrame of current weather for a city, or None."""
    return fetch_city(city.strip())


def clear_weather_cache():
    """Force a refresh (call this from a button if you want)."""
    load_weather.clear()