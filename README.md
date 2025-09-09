# Laptop Price Prediction

This project predicts laptop prices based on their specifications using machine learning. It includes data analysis, feature engineering, model training, and a Streamlit web app for interactive predictions.

## Project Structure

- `miniproject.ipynb` – Data cleaning, EDA, feature engineering, model training, and saving artifacts.
- `app.py` – Streamlit app for predicting laptop prices.
- `dataset/laptop_price.csv` – Source dataset.
- `encoders.pkl`, `columns.pkl`, `price_model.pkl` – Saved model and preprocessing artifacts.
- `requirement.txt` – Python dependencies.

## Setup

1. **Install dependencies:**
   ```sh
   pip install -r requirement.txt
   ```

2. **Run the notebook:**
   - Open `miniproject.ipynb` in Jupyter or VS Code.
   - Execute all cells to preprocess data and train the model.

3. **Run the web app:**
   ```sh
   streamlit run app.py
   ```

## Usage

- Select laptop specifications in the web app to get a predicted price.
- The model uses features like company, product, type, CPU, RAM, memory, GPU, OS, screen size, resolution, and weight.

## Files

- [`miniproject.ipynb`](miniproject.ipynb): Main notebook for data analysis and model building.
- [`app.py`](app.py): Streamlit app for predictions.
- [`dataset/laptop_price.csv`](dataset/laptop_price.csv): Raw data.
- [`encoders.pkl`](encoders.pkl), [`columns.pkl`](columns.pkl), [`price_model.pkl`](price_model.pkl): Model and preprocessing files.
## Requirements

See [`requirement.txt`](requirement.txt) for required Python packages.

## Notes

- Predictions are based on a trained regression model and may not be 100% accurate.
- For best results, ensure all input fields are selected in the web app.