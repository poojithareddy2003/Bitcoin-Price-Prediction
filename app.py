import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
import os
import base64
import requests
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

if 'users' not in st.session_state:
    st.session_state.users = {}
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "bitcoin_price_training.csv")
REGISTER_BACKGROUND = os.path.join(BASE_DIR, "firstim.jpg")
MAIN_BACKGROUND = os.path.join(BASE_DIR, "bitcn.jpg")

@st.cache_data
def load_data():
    if not os.path.exists(FILE_PATH):
        st.error("Dataset file not found!")
        st.stop()

    data = pd.read_csv(FILE_PATH)
    for col in ['Open', 'High', 'Low', 'Close', 'Market Cap', 'Volume']:
        data[col] = data[col].astype(str).str.replace(',', '', regex=True)
        data[col] = pd.to_numeric(data[col], errors='coerce')
    data['Date'] = pd.to_datetime(data['Date'], errors='coerce')
    data.sort_values('Date', inplace=True)
    data.fillna(data.median(), inplace=True)
    data['50_MA'] = data['Close'].rolling(window=50).mean()
    data['200_MA'] = data['Close'].rolling(window=200).mean()
    return data

@st.cache_resource
def train_model(data):
    features = ['Open', 'High', 'Low', 'Market Cap', 'Volume', '50_MA', '200_MA']
    data = data.dropna()
    X = data[features]
    y = data['Close']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    accuracy = 100 - (rmse / y.mean() * 100)
    return model, rmse, accuracy

def get_live_bitcoin_price():
    btc_url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
    forex_url = "https://api.exchangerate-api.com/v4/latest/USD"

    try:
        btc_response = requests.get(btc_url)
        forex_response = requests.get(forex_url)

        if btc_response.status_code == 200 and forex_response.status_code == 200:
            btc_data = btc_response.json()
            forex_data = forex_response.json()
            live_price_usd = btc_data['bitcoin']['usd']
            exchange_rates = {
                "USD": 1.0,
                "EUR": forex_data['rates']['EUR'],
                "GBP": forex_data['rates']['GBP'],
                "INR": forex_data['rates']['INR']
            }
            return live_price_usd, exchange_rates
        else:
            return None, None
    except Exception as e:
        st.error(f"Error fetching live price: {e}")
        return None, None

def set_background(image_path):
    try:
        with open(image_path, "rb") as f:
            encoded_string = base64.b64encode(f.read()).decode()
        background_style = f"""
        <style>
        .stApp {{
            background: url("data:image/jpeg;base64,{encoded_string}") no-repeat center center fixed;
            background-size: cover;
        }}
        </style>
        """
        st.markdown(background_style, unsafe_allow_html=True)
    except FileNotFoundError:
        st.error("❌ Background image not found! Check the file path.")

def register_page():
    set_background(REGISTER_BACKGROUND)
    st.title("Bitcoin Price Prediction")
    name = st.text_input("Full Name")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Register"):
        if username and password:
            st.session_state.users[username] = password
            st.success("✅ Registration successful! Please log in.")
            st.session_state.logged_in = True
        else:
            st.error("❌ Please fill in all fields.")

def main_page():
    if not st.session_state.logged_in:
        register_page()
        return

    set_background(MAIN_BACKGROUND)
    st.sidebar.markdown("<h1 style='color: pink;'>Welcome To Bitcoin Price Prediction</h1>", unsafe_allow_html=True)

    choice = st.sidebar.radio("Go to", ["Dataset", "Graph", "Prediction", "Model Performance", "Live Prediction"])

    data = load_data()
    model, rmse, accuracy = train_model(data)

    if choice == "Dataset":
        st.title("📊 Bitcoin Dataset")
        st.dataframe(data)

    elif choice == "Graph":
        st.title("📈 Bitcoin Price Graph")
        fig = px.line(data, x='Date', y=['Close', '50_MA', '200_MA'], title='Bitcoin Price with Moving Averages')
        st.plotly_chart(fig)

    elif choice == "Prediction":
        st.title("🔮 Bitcoin Price Prediction")
        open_price = st.number_input("Open Price", value=0.0, step=0.1)
        high_price = st.number_input("High Price", value=0.0, step=0.1)
        low_price = st.number_input("Low Price", value=0.0, step=0.1)
        market_cap = st.number_input("Market Cap", value=0.0, step=100000.0)
        volume = st.number_input("Volume", value=0.0, step=100000.0)
        ma_50 = st.number_input("50-Day Moving Avg", value=0.0, step=0.1)
        ma_200 = st.number_input("200-Day Moving Avg", value=0.0, step=0.1)
        currency = st.selectbox("Select Currency", ["USD", "EUR", "GBP", "INR"])

        if st.button("Predict Price"):
            # Check if any value is zero or invalid
            if any(val <= 0 for val in [open_price, high_price, low_price, market_cap, volume, ma_50, ma_200]):
                st.error("❌ Please fill in all fields with valid values.")
            elif high_price < open_price or high_price < low_price:
                st.error("❌ Error: High Price should be greater than or equal to both Open Price and Low Price.")
            elif open_price < low_price or open_price > high_price:
                st.error("❌ Error: Open Price should be between Low Price and High Price.")
            elif low_price > high_price:
                st.error("❌ Error: Low Price cannot be greater than High Price.")
            else:
                input_features = [[open_price, high_price, low_price, market_cap, volume, ma_50, ma_200]]
                prediction_usd = model.predict(input_features)[0]

                live_price_usd, exchange_rates = get_live_bitcoin_price()
                if exchange_rates:
                    conversion_rate = exchange_rates[currency]
                    converted_prediction = prediction_usd * conversion_rate
                    st.success(f"💰 Predicted Price in {currency}: **{converted_prediction:.2f} {currency}**")
                else:
                    st.warning(f"💰 Predicted Price in USD: **{prediction_usd:.2f} USD** (conversion failed)")

    elif choice == "Model Performance":
        st.title("📊 Random Forest Model Performance")
        st.write(f"📉 RMSE: **{rmse:.2f}**")
        st.write(f"✅ Model Accuracy: **{accuracy:.2f}%**")

    elif choice == "Live Prediction":
        st.title("🔮 Live Bitcoin Price Prediction")
        currency = st.selectbox("Select Currency", ["USD", "EUR", "GBP", "INR"])

        if st.button("Get Live Prediction"):
            live_price, exchange_rates = get_live_bitcoin_price()
            if live_price and exchange_rates:
                converted_price = live_price * exchange_rates[currency]
                st.write(f"💰 Live Bitcoin Price in {currency}: **{converted_price:.2f} {currency}**")
            else:
                st.error("⚠️ Failed to fetch live price.")

if __name__ == "__main__":
    main_page()
