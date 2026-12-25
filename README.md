# The Random Wiki

**CST1510 Software Development Project — Coursework 2**  
**Student:** Nicholas Chapman (M01089307)  
**Programme:** BSc Cyber Security  

The Random Wiki is a multi-page Streamlit web application that brings together a login-protected SQLite database, COVID-19 analytics, live weather and earthquake feeds, and a Groq-powered AI assistant.

---

## What It Is

The Random Wiki is a self-contained data portal built with Python and Streamlit. Users can register an account, log in, browse and manage a cleaned COVID-19 country dataset, explore a configurable analytics dashboard, chat with an AI assistant powered by Groq, check current weather for any city and province, and view recent global earthquakes on an interactive map.

Every page except the login screen is protected by `require_login()`, so unauthenticated users cannot access data views or APIs.

---

## Features

- **Authentication:** Register and log in with bcrypt-hashed passwords stored in SQLite.
- **Data Explorer (`1_Data.py`):** Browse, search, filter, and inspect the COVID-19 country records in the database.
- **Dashboard (`2_Dashboard.py`):** Choose a text column to group by and a numeric measure to plot; shows headline metrics, ranked bar charts, and a distribution summary.
- **Manage Records (`3_Manage.py`):** Create, update, and delete records in the SQLite `records` table.
- **Weather (`4_Weather.py`):** Search any city via OpenWeatherMap and display temperature, humidity, pressure, wind speed, and description, with a snow effect when it is snowing :)
- **Earthquakes (`5_Earthquake.py`):** Live magnitude 2.5+ events from the USGS API, rendered on a PyDeck map alongside a sortable data table.
- **Ask AI (`6_Ask_AI.py`):** Conversational assistant powered by Groq via `app_model/ai.py`.
- **Theme:** Catppuccin Mocha dark theme configured through `.streamlit/config.toml`. (My personal favrite ;) )
- **Containerisation:** `Dockerfile` included for reproducible deployment. (Still a work in progress)

---

## Project Structure

```text
CST1510_CW2/
├── main.py                  # Entry point: login, register, landing page
├── fetch_data.py            # disease.sh COVID API → DATA/raw.csv
├── fetch_weather.py         # OpenWeatherMap API + cleaning
├── fetch_earthquake.py      # USGS Earthquake API + cleaning
├── load_data.py             # Loads raw.csv into DATA/app.db
├── load_weather.py          # Cached weather loader (@st.cache_data)
├── load_earthquake.py       # Cached earthquake loader (@st.cache_data)
├── app_model/
│   ├── __init__.py
│   ├── db.py                # SQLite connection helper
│   ├── schema.py            # CREATE TABLE statements
│   ├── records.py           # CRUD for the records table
│   ├── users.py             # Registration, login, user lookup
│   ├── session.py           # init_session, log_in, log_out, require_login
│   └── ai.py                # Groq API client wrapper
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   ├── 4_Weather.py
│   ├── 5_Earthquake.py
│   └── 6_Ask_AI.py
├── DATA/
│   ├── app.db               # SQLite database (generated)
│   └── raw.csv              # Cleaned COVID data
├── .streamlit/
│   ├── config.toml          # Catppuccin theme
│   └── secrets.toml         # API keys (ignored by Git)
├── tests/                   # Automated tests
├── practice/                # Coursework practice notebooks
├── Dockerfile               # Deployment config
├── requirements.txt         # Dependencies 
├── .gitignore               # Non exposable / unnecsary cache / dependencies
└── README.md                # This current file