# ⚔️ Prompt Battle Arena

Compare free AI models side-by-side.  
Send the same prompt to **Gemini**, **Groq**, and **OpenRouter free models**, then vote for the best answer.

## Features
- Parallel calls to multiple free models
- Side-by-side comparison
- Voting system (👍 / 👎)
- Battle history
- Clean modern UI with Streamlit

## Supported Free Models
- Google Gemini 2.0 Flash
- Groq (Llama 3.3 70B)
- OpenRouter free models (`:free` suffix)

## Quick Start

1. **Clone the repo**
```bash
git clone https://github.com/Mohamadx2/ai-prompt-battle.git
cd ai-prompt-battle
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Add your free API keys**
```bash
cp .env.example .env
# Edit .env and paste your keys
```

4. **Run the app**
```bash
streamlit run app.py
```

## Get Free API Keys
- [Google AI Studio](https://aistudio.google.com/apikey)
- [Groq Console](https://console.groq.com/keys)
- [OpenRouter](https://openrouter.ai/keys)

## Deploy for free on Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **New app** → select this repository → Main file path: `app.py`
3. In **Settings → Secrets**, add:
```toml
GOOGLE_API_KEY = "your_key"
GROQ_API_KEY = "your_key"
OPENROUTER_API_KEY = "your_key"
```

## License
MIT
