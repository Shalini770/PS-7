import os
from google import genai
from google.genai import types

_client = None

def get_client():
    global _client
    if _client is None:
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY environment variable is not set")
        _client = genai.Client(api_key=api_key)
    return _client

def translate_text(text, target_language='hi'):
    if target_language == 'en':
        return text
    
    language_map = {
        'hi': 'Hindi',
        'en': 'English',
        'or': 'Odia'
    }
    
    target_lang_name = language_map.get(target_language, 'Hindi')
    
    prompt = f"Translate the following text to {target_lang_name}. Return only the translation:\n\n{text}"
    
    try:
        response = get_client().models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        
        return response.text if response.text else text
    
    except Exception as e:
        print(f"Translation error: {e}")
        return text
