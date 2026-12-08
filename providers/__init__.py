from .gemini import call_gemini
from .groq_provider import call_groq

PROVIDERS = {
    "Gemini 3.8 Flash": call_gemini,
    "Groq (GPT-OSS 120B)": call_groq,
}
