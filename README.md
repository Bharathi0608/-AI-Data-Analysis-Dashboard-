# 📊 AI Data Analysis Dashboard

An enterprise-grade, AI-powered data analysis dashboard built with **Streamlit** and **Google Gemini**.

Upload any CSV or Excel file to instantly visualize, forecast, and analyze your data using natural language.

## Screenshots

## Screenshots

### 🏠 Landing Page

![Landing Page](screenshots/landing_page.jpeg)

### 📊 Dashboard

![Dashboard](screenshots/dashboard.jpeg)

### 🤖 AI Analyst Core

![AI Analyst](screenshots/ai_analyst.jpeg)


## Features

- 📈 **Dynamic Visualizations** — Interactive Plotly charts with X/Y axis selection and chart type switching
- 🔮 **Time Series Forecasting** — Powered by Meta's Prophet ML model
- 🤖 **AI Analyst Core** — Ask questions about your data in plain English, powered by Google Gemini
- 🔬 **Advanced Filtering** — Sidebar filters to dynamically slice any dataset
- 💅 **Premium Dark UI** — Glassmorphism, hover animations, and neon accents

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your Gemini API Key
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_api_key_here
```
Get a free key at [Google AI Studio](https://aistudio.google.com/).

### 5. Run the app
```bash
streamlit run app.py
```

## Tech Stack

| Tool | Purpose |
|---|---|
| Streamlit | Web UI framework |
| Plotly | Interactive charts |
| Pandas | Data processing |
| Prophet | Time series forecasting |
| Google Gemini | Generative AI analyst |
| python-dotenv | Secure API key loading |
