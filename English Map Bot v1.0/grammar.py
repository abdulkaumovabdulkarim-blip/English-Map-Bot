# grammar.py

import requests
import json
import os
from dotenv import load_dotenv
from storage import get_user_lang
load_dotenv()

# Берем ключ из .env
API_KEY = os.getenv("GEMINI_API_KEY")

# ТОТ САМЫЙ URL, который сработал в тесте!
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent?key={API_KEY}"

async def check_grammar_with_gemini(text: str, lang: str):
    """
    Отправляет текст пользователя в Gemini и возвращает разбор ошибок.
    """
    # Определяем название языка текстом для промпта
    lang_name = "Russian" if lang == "ru" else "Uzbek" if lang == "uz" else "English"

    prompt = f"""
    You are a strict English grammar assistant. 
    Analyze ONLY English text. If the text is NOT in English, just reply: "NOT_ENGLISH_ERROR".
    
    If the text is in English:
    1. If it's perfect, reply: "PERFECT_MARKER".
    2. If there are mistakes, follow this STRICT structure in {lang_name}:

    ❌ **Original:** [text with mistakes]
    ✅ **Fixed:** [only corrected version]
    ℹ️ **Why:** [1-2 short sentences in {lang_name} about the main error]

    NO greetings, NO "Hello!", NO "As your teacher". Just the facts.
    
    Text to analyze: "{text}"
    """

    payload = {
        "contents": [{
            "parts": [{"text": prompt}]
        }]
    }
    
    headers = {'Content-Type': 'application/json'}

    try:
        # Используем обычный requests (или aiohttp, если хочешь полную асинхронность)
        response = requests.post(URL, headers=headers, data=json.dumps(payload))
        res_json = response.json()

        if response.status_code == 200:
            ai_text = res_json['candidates'][0]['content']['parts'][0]['text'].strip()
            
            # Если Gemini прислал маркер идеального текста
            if "PERFECT_MARKER" in ai_text:
                return "GRAMMAR_IS_PERFECT" # Вернем специальную строку
                
            return ai_text
        else:
            error_msg = res_json.get('error', {}).get('message', 'Unknown error')
            print(f"❌ AI Error: {error_msg}")
            return None

    except Exception as e:
        print(f"⚠️ Connection Error: {e}")
        return None