# 🌍 Language Translator Using Groq API

This project provides a simple yet powerful Language Translator leveraging Groq LLMs, LangChain, LangSmith, and Streamlit. It consists of a FastAPI backend serving translation requests via Groq and a Streamlit frontend for user interaction.

## Features

- Translate text into 10 major languages (French, Spanish, German, Italian, Portuguese, Russian, Chinese, Japanese, Korean, Arabic).
- Powered by Groq's `gemma2-9b-it` model via LangChain.
- Easy-to-use Streamlit UI.
- FastAPI backend for scalable API serving.
- Optional LangSmith tracing for experiment tracking.

---

## Project Structure

```
.
├── client.py    # Streamlit frontend
├── serve.py     # FastAPI backend with LangChain chain
├── .env         # Environment variables (API keys etc.)
├── README.md    # This file
```

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/ManteshMhetre/Language-Translator-Using-Groq-API.git
cd Language-Translator-Using-Groq-API
```

### 2. Install dependencies

It's recommended to use a virtual environment.

```bash
python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

If `requirements.txt` is missing, install manually:

```bash
pip install streamlit fastapi "langchain-core>=0.1.0" "langchain-groq" "langserve" python-dotenv requests uvicorn
```

### 3. Set up environment variables

Create a `.env` file in the project root:

```
GROQ_API_KEY=your-groq-api-key
LANGCHAIN_API_KEY=your-langchain-api-key      # Optional (for LangSmith tracing)
LANGCHAIN_PROJECT=your-langchain-project-name # Optional
```

---

## Usage

### 1. Start the FastAPI backend

```bash
python serve.py
```

This will start the backend at `http://127.0.0.1:8000`.

### 2. Run the Streamlit client

In a separate terminal:

```bash
streamlit run client.py
```

### 3. Open the UI

Visit `http://localhost:8501` in your browser. Enter text and select a target language to get translations.

---

## How It Works

- **Streamlit Client (`client.py`):**

  - Collects text and target language from the user.
  - Sends a POST request to the FastAPI backend.
  - Displays the translated text.

- **FastAPI Backend (`serve.py`):**
  - Uses LangChain's `ChatPromptTemplate` to format translation prompts.
  - Integrates Groq's LLM via `langchain_groq`.
  - Optionally tracks via LangSmith.
  - Exposes `/chain/invoke` endpoint to handle translation requests.

---

## Environment Variables

- `GROQ_API_KEY`: Your Groq API key.
- `LANGCHAIN_API_KEY`: (Optional) LangSmith tracking key.
- `LANGCHAIN_PROJECT`: (Optional) LangSmith project name.

---

## Troubleshooting

- **API Key Error:**  
  Ensure `.env` is configured and valid keys are provided.
- **Port Already Used:**  
  Change the port in `serve.py` if necessary.
- **Dependencies:**  
  Use the correct Python version (recommended: 3.10+).

---

## License

MIT

---

## Credits

- [Groq](https://groq.com/)
- [LangChain](https://www.langchain.com/)
- [LangSmith](https://smith.langchain.com/)
- [Streamlit](https://streamlit.io/)
