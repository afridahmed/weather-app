# ⛅ Weather App

A simple Python command-line weather app that fetches real-time weather data for any city in the world using the OpenWeatherMap API.

---

## 📸 Preview

```
==================================================
              ⛅  WEATHER APP  ⛅
==================================================

🌍 Enter city name: London

--------------------------------------------------
🌍 London, GB
🌡️  Temperature  : 18.5°C
🤔 Feels Like   : 16.2°C
🌤️  Description  : Partly Cloudy
💧 Humidity     : 72%
💨 Wind Speed   : 14.3 km/h
--------------------------------------------------
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x
- A free OpenWeatherMap API key → [Get one here](https://openweathermap.org/api)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/afridahmed/weather-app.git
   cd weather-app
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # Mac/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create your `.env` file**
   ```
   WEATHER_API_KEY=your_api_key_here
   ```

5. **Run the app**
   ```bash
   python app.py
   ```

---

## 🌍 How It Works

1. Enter any city name when prompted
2. The app calls the OpenWeatherMap API
3. Displays real-time weather data for that city

---

## 📁 Project Structure

```
weather-app/
├── app.py              ← Main app logic
├── .env                ← Your secret API key (never pushed to GitHub)
├── .gitignore          ← Protects .env from GitHub
├── requirements.txt    ← Required libraries
└── README.md           ← Project documentation
```

---

## 🛠️ Built With

- [Python 3](https://www.python.org/)
- [Requests](https://requests.readthedocs.io/) — Fetches data from the internet
- [OpenWeatherMap API](https://openweathermap.org/api) — Real-time weather data
- [python-dotenv](https://pypi.org/project/python-dotenv/) — Manages secret API key

---

## 👤 Author

**Afrid Ahmed**
- GitHub: [@afridahmed](https://github.com/afridahmed)

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).
