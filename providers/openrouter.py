import os
from openai import OpenAI
from tenacity import retry, stop_after_attempt, wait_exponential

# Popular free models on OpenRouter (update if needed)
FREE_MODELS = [
    "google/gemma-2-9b-it:free",
    "meta-llama/llama-3.2-3b-instruct:free",
    "qwen/qwen-2.5-7b-instruct:free",
    "microsoft/phi-3-mini-128k-instruct:free",
]

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
def call_openrouter(prompt: str, model: str = None) -> str:
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return "❌ OPENROUTER_API_KEY not set"

    if model is None:
        model = FREE_MODELS[0]

    client = OpenAI(
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1",
        default_headers={
            "HTTP-Referer": "https://github.com/yourusername/prompt-battle-arena",
            "X-Title": "Prompt Battle Arena"
        }
    )

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=2048
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ OpenRouter Error: {str(e)}"
