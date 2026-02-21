# Learn AI (Stock Analysis)

A modern FastAPI web application that leverages AI to provide detailed analysis of stocks, specifically focused on the Indonesian Stock Exchange (IDX).

## 🚀 Features

- **AI-Powered Analysis**: Uses advanced reasoning models (like Qwen-3 via OpenRouter) to analyze stock performance and potential.
- **Syariah Compliance**: The AI strictly analyzes only Syariah-compliant stocks. Requests for non-Syariah stocks will be rejected.
- **Localized Insights**: All analysis is provided in **Bahasa Indonesia** for better accessibility to local investors.
- **Standardized Reporting**: Each analysis follows a structured format including performance summaries, technical patterns, and future outlooks.
- **FastAPI Backend**: High-performance, asynchronous Python backend.


## 🛠️ Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **AI Integration**: [OpenAI Python SDK](https://github.com/openai/openai-python) (via [OpenRouter](https://openrouter.ai/))
- **Templating**: [Jinja2](https://palletsprojects.com/p/jinja/)
- **Formatting**: [Markdown](https://python-markdown.github.io/)
- **Tooling**: [uv](https://github.com/astral-sh/uv)

## 🏗️ Project Structure

```text
.
├── app/                # Main application package
│   ├── modules/        # Domain-driven modules (e.g., stocks)
│   ├── utils/          # Utility functions (AI client config)
│   └── main.py         # FastAPI application entry point
├── templates/          # Jinja2 HTML templates
├── main.py             # CLI/Sandbox script for testing
├── pyproject.toml      # Project dependencies and configuration
└── .env                # Environment variables (API keys)
```

## ⚙️ Setup & Installation

### 1. Prerequisites
- Python 3.13+
- [uv](https://github.com/astral-sh/uv) installed

### 2. Environment Variables
Create a `.env` file in the root directory and add your OpenRouter API key:
```bash
OPENAI_API_KEY=your_openrouter_api_key_here
```

### 3. Install Dependencies
```bash
uv sync
```

### 4. Running the Application
Start the development server:
```bash
uvicorn app.main:app --reload
```
The app will be available at `http://localhost:8000`.

## 🧪 Testing the AI logic
You can run the standalone script to test the AI integration directly:
```bash
python main.py
```

## 🤖 AI Operating Rules & Compliance

This application operates under strict guidelines and guardrails defined in the system prompt:

### ✅ Guidelines:
- **Language**: All responses are generated in **Bahasa Indonesia**.
- **Syariah Focus**: Only Syariah-compliant stocks are accepted for analysis.
- **Structured Output**: Includes Summary, Significant Events, Technical Indicators, and Future Insights.
- **Accessibility**: Uses clear, concise language suitable for a general audience.

### 🚫 Guardrails (Safety):
- **No Financial Advice**: The system does NOT provide specific investment recommendations.
- **Syariah Enforcement**: Non-Syariah stocks will trigger an error message and will not be analyzed.
- **No Certainty**: Predictions are presented as probabilities/insights, not absolute certainties.
- **Neutrality**: Analysis is based on factual data, avoiding personal biases or opinions.

---
*Created as part of the Learn AI series.*
