from django.shortcuts import render
from django.http import JsonResponse
from django.conf import settings
import google.generativeai as genai

# View para sa homepage
def home_view(request):
    return render(request, 'shop/home.html')


# --- LOGIC PARA SA CHATBOT ---
try:
    genai.configure(api_key=settings.GOOGLE_API_KEY)
    safety_settings = [
        {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
        {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
        {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
        {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
    ]
    # Ito ang model na 100% gagana para sa iyo
    model = genai.GenerativeModel('gemini-flash-latest', safety_settings=safety_settings)
except Exception as e:
    print(f"CRITICAL ERROR sa pag-configure ng Google AI: {e}")
    model = None

def get_chatbot_response(request):
    if request.method != 'POST' or not model:
        error_message = 'API not configured.' if not model else 'Invalid request'
        return JsonResponse({'response': error_message}, status=400)

    try:
        message = request.POST.get('message')
        if not message:
            return JsonResponse({'response': 'Empty message received.'}, status=400)

        system_prompt = (
            "You are a friendly chatbot for TinyMemories Shop. "
            "Keychains (Heart, Circle, Square, Rectangle) cost ₱30.00. "
            "Photo Prints (2R, 4R, 5R, 8R) cost ₱15, ₱20, ₱35, and ₱60. "
            "Keep answers very short and simple."
        )
        full_prompt = f"{system_prompt}\n\nUser: {message}\nChatbot:"
        
        response = model.generate_content(full_prompt)
        bot_response = response.text
        return JsonResponse({'response': bot_response})
    except Exception as e:
        print(f"!!! CHATBOT API ERROR: {e}")
        error_for_user = "Sorry, an unexpected error occurred."
        return JsonResponse({'response': error_for_user}, status=500)
