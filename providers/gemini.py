import os
import google.generativeai as genai
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
def call_gemini(prompt: str, model: str = "gemini-2.0-flash") -> str:
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        return "❌ GOOGLE_API_KEY not set"

    genai.configure(api_key=api_key)
    model_instance = genai.GenerativeModel(model)

    try:
        response = model_instance.generate_content(
            prompt,
            generation_config={"temperature": 0.7, "max_output_tokens": 2048}
        )
        return response.text.strip() if response.text else "Empty response"
    except Exception as e:
        return f"❌ Gemini Error: {str(e)}"
