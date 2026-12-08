import os
import google.generativeai as genai
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
def call_gemini(prompt: str, model: str = "gemini-3.8-flash") -> str:
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        return "❌ GOOGLE_API_KEY not set in Secrets / .env"

    genai.configure(api_key=api_key)
    model_instance = genai.GenerativeModel(model)

    try:
        response = model_instance.generate_content(
            prompt,
            generation_config={
                "temperature": 0.7,
                "max_output_tokens": 2048,
            }
        )
        if response.text:
            return response.text.strip()
        return "Empty response from Gemini"
    except Exception as e:
        return f"❌ Gemini Error: {str(e)}"
