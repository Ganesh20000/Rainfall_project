# 🌧️ Rainfall Predictor

A machine learning web app that predicts whether it will rain based on weather inputs like humidity, pressure, temperature, and wind speed — built with Streamlit and deployed via Docker.

---

## 🚀 Live Demo

> Run locally using Docker — see setup instructions below.

---

## 📌 Features

- 🌡️ Input real-time weather parameters
- 🤖 Prediction using an ensemble Voting Classifier (Gradient Boosting + XGBoost)
- 🔢 Rainfall probability score with a visual progress bar
- 🐳 Fully Dockerized for easy deployment
- 🎨 Dark-themed Streamlit UI

---

## 🧠 ML Pipeline

| Step | Details |
|------|---------|
| Preprocessing | Imputation + Standard Scaling |
| Models | Gradient Boosting, XGBoost |
| Tuning | Optuna (50 trials per model) |
| Ensemble | Voting Classifier (majority vote) |
| Evaluation | Accuracy Score on test set |

---

## 📂 Project Structure

```
rainfall-predictor/
├── app.py                  # Streamlit frontend
├── model.pkl               # Trained Voting Classifier
├── imputer.pkl             # Fitted imputer
├── scaler.pkl              # Fitted scaler
├── Dockerfile              # Docker image config
├── docker-compose.yml      # Docker Compose setup
├── requirements.txt        # Python dependencies
└── README.md
```

---

## ⚙️ Input Features

| Feature | Description |
|--------|-------------|
| Pressure | Atmospheric pressure in hPa |
| Max/Min/Avg Temperature | Temperature readings in °C |
| Dew Point | Dew point temperature in °C |
| Humidity | Relative humidity in % |
| Cloud Cover | Cloud cover in oktas (0–8) |
| Sunshine | Hours of sunshine |
| Wind Direction | Wind direction in degrees |
| Wind Speed | Wind speed in km/h |
| Day of Week | Day encoded as 0–6 |

---

## 🐳 Run with Docker

**1. Clone the repo**
```bash
git clone https://github.com/your-username/rainfall-predictor.git
cd rainfall-predictor
```

**2. Build and run**
```bash
docker compose up --build
```

**3. Open in browser**
```
http://localhost:8501
```

---

## 💻 Run Locally (without Docker)

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 📦 Requirements

```
streamlit==1.35.0
numpy==1.26.4
scikit-learn
xgboost
optuna
```

---

## 📊 Model Performance

| Model | Accuracy |
|-------|----------|
| Gradient Boosting | ~XX% |
| XGBoost | ~XX% |
| Voting Classifier | ~XX% |

> Replace XX% with your actual results before publishing.

---

## 🔮 Future Scope

- Integrate live weather API (OpenWeatherMap)
- Add LightGBM to the ensemble
- Deploy on AWS / GCP / Render
- Add SHAP explainability for predictions

---

## 👨‍💻 Team

Built with ❤️ at **[Team pandyas]** — [Your Team Name]

---

## 📄 License

MIT License
