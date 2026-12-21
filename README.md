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
- `bitcoin_price_prediction.ipynb` — Jupyter Notebook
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
- The current application code may contain a computer-specific absolute dataset or image path. For use on another computer, update those paths to relative paths pointing to the files in this repository.
- The login/register state is maintained in Streamlit session state; it is a demonstration interface, not a production authentication system.

## Author

Karri Venkata Poojitha
