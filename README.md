# ⚔️ Prompt Battle Arena

Compare free AI models side-by-side.  
Send the same prompt to **Gemini 3.8 Flash** and **Groq (GPT-OSS 120B)**, then vote for the best answer.

## Features
- Parallel calls to free models
- Side-by-side comparison
- Voting system (👍 / 👎)
- Battle history
- Clean modern UI with Streamlit

## Models (automatic)
- **Gemini 3.8 Flash** (Google free tier)
- **Groq GPT-OSS 120B** (Groq free tier)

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

## Deploy for free on Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **New app** → select this repository → Main file path: `app.py`
3. In **Settings → Secrets**, add:
```toml
GOOGLE_API_KEY = "your_key"
GROQ_API_KEY = "your_key"
```

## License
MIT
