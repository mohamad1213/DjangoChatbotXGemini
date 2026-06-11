from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .helpers import ask_gemini
import logging

logger = logging.getLogger(__name__)

def chatbot_view(request):
    """Render the chatbot page"""
    return render(request, "chatbot/chat.html")


@require_http_methods(["POST"])
def chat_api(request):
    """
    Handle chat API requests and return responses from Gemini API
    """
    try:
        message = request.POST.get("message", "").strip()

        if not message:
            return JsonResponse({
                "error": "Pesan tidak boleh kosong"
            }, status=400)

        # Get response from Gemini
        answer = ask_gemini(message)

        return JsonResponse({
            "response": answer,
            "status": "success"
        }, status=200)

    except Exception as e:
        logger.error(f"Error in chat_api: {str(e)}")
        return JsonResponse({
            "error": f"Terjadi kesalahan: {str(e)}"
        }, status=500)