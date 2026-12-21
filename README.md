# Bitcoin Price Prediction System

A Python-based Bitcoin price analysis and prediction application built with Streamlit and machine learning.

## Project overview

The application loads historical Bitcoin market data, prepares numerical features, trains a Random Forest regression model, and provides interactive pages for exploring the dataset, viewing price graphs, making predictions, checking model performance, and viewing live Bitcoin prices.

## Features

- User registration and login interface
- Historical Bitcoin dataset exploration
- Bitcoin price visualizations
- Price prediction using a Random Forest Regressor
- Model evaluation using Root Mean Squared Error (RMSE) and a calculated accuracy indicator
- Live Bitcoin price and currency conversion data through external APIs

## Technologies

- Python
- Streamlit
- Pandas and NumPy
- Plotly
- Scikit-learn
- Requests
- CoinGecko API and ExchangeRate API

## Project files

- `app.py` — Streamlit application
- `bitcoin_price_training.csv` — historical training dataset
- `firstim.jpg`, `bitcn.jpg` — application background images
- `requirements.txt` — Python dependencies

## Run locally

1. Clone this repository:

   ```bash
   git clone https://github.com/poojithareddy2003/Bitcoin-Price-Prediction.git
   cd Bitcoin-Price-Prediction
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```bash
   .venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   streamlit run app.py
   ```

## Dataset

The application uses `bitcoin_price_training.csv`. Keep the CSV file in the same project folder as `app.py`.

## Notes

- Live price information requires an internet connection and depends on the availability of the external APIs.
- Model results depend on the dataset and train/test split.
- Dataset and background image paths are relative to the project folder, so the app can locate these files when the repository is cloned.
- The login/register state is maintained in Streamlit session state; it is a demonstration interface, not a production authentication system.

## Screenshots

### Application Screenshots

![Screenshot 48](Screenshot%20(48).png)

![Screenshot 49](Screenshot%20(49).png)

![Screenshot 50](Screenshot%20(50).png)

![Screenshot 51](Screenshot%20(51).png)

![Screenshot 52](Screenshot%20(52).png)

![Screenshot 53](Screenshot%20(53).png)

![Screenshot 56](Screenshot%20(56).png)

![Screenshot 57](Screenshot%20(57).png)

![Screenshot 58](Screenshot%20(58).png)

![Screenshot 59](Screenshot%20(59).png)

![Screenshot 60](Screenshot%20(60).png)

## Author

Karri Venkata Poojitha
