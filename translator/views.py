
from django.shortcuts import render
import requests

GROQ_API_KEY = ""
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

def translate_text(text, direction):
    if direction == "en-ur":
        prompt = f"Translate the following English text to Urdu:\n{text}"
    else:
        prompt = f"Translate the following Urdu text to English:\n{text}"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "openai/gpt-oss-120b",
    "messages": [
        {"role": "user", "content": prompt}
    ],
    "temperature": 0.2
    }
    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=data)
        result = response.json()
        if response.status_code != 200:
            error_message = result.get("error", {}).get("message", "Unknown error")
            return f"Translation failed: {error_message}"
        if "choices" in result and result["choices"]:
            return result["choices"][0]["message"]["content"].strip()
        return "Translation failed: No choices returned."
    except Exception as e:
        return f"Translation failed: {str(e)}"

def home(request):
    translated_text = None
    if request.method == "POST":
        input_text = request.POST.get("input_text", "")
        direction = request.POST.get("direction", "en-ur")
        if input_text.strip():
            translated_text = translate_text(input_text, direction)
    return render(request, "home.html", {"translated_text": translated_text})

