from .gemini import call_gemini
from .groq_provider import call_groq
from .openrouter import call_openrouter

PROVIDERS = {
    "Gemini 3.8 Flash": call_gemini,
    "Groq ("canopylabs/orpheus-v1-english)": call_groq,
    "OpenRouter (Free)": call_openrouter,
}
