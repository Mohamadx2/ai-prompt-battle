from .gemini import call_gemini
from .groq_provider import call_groq
from .openrouter import call_openrouter

PROVIDERS = {
    "Gemini 3.8 Flash": call_gemini,
    "Groq (Llama 3.3 70B)": call_groq,
    "OpenRouter (Free)": call_openrouter,
}
