import streamlit as st
import pydeck as pdk

from load_earthquake import load_earthquakes, clear_earthquake_cache

st.title("🌍 Recent Earthquakes")
st.write("Live data from the USGS Earthquake API (magnitude 2.5+, last 500 events).")

col_refresh, _ = st.columns([1, 4])
with col_refresh:
    if st.button("🔄 Refresh"):
        clear_earthquake_cache()
        st.rerun()

df = load_earthquakes()
if df is None or df.empty:
    st.error("Could not fetch earthquake data.")
else:
    st.metric("Total earthquakes", len(df))
    st.metric("Strongest", f"{df['magnitude'].max():.1f}")

    # Map: circle size = magnitude
    df["size"] = df["magnitude"] * 30000
    st.pydeck_chart(pdk.Deck(
        initial_view_state=pdk.ViewState(latitude=20, longitude=0, zoom=1),
        layers=[
            pdk.Layer(
                "ScatterplotLayer",
                data=df,
                get_position=["longitude", "latitude"],
                get_radius="size",
                get_fill_color=[255, 80, 80, 160],
                pickable=True,
            ),
        ],
        tooltip={"text": "{place}\nMagnitude: {magnitude}"},
    ))

    st.subheader("All events")
    st.dataframe(df, use_container_width=True)