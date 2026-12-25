"""
load_earthquake.py - cached earthquake loader for the Earthquake page.
"""

import streamlit as st

from fetch_earthquake import fetch_earthquakes


@st.cache_data(ttl=600)
def load_earthquakes():
    return fetch_earthquakes()


def clear_earthquake_cache():
    load_earthquakes.clear()