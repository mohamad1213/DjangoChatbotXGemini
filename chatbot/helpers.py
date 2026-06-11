import os
import logging
import google.generativeai as genai
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

load_dotenv()

# Configure Gemini API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    logger.warning("GEMINI_API_KEY tidak ditemukan di environment variables")

genai.configure(api_key=api_key)

# Initialize the model
model = genai.GenerativeModel("gemini-2.5-flash")

def ask_gemini(prompt):
    """
    Send a prompt to Gemini API and get a response
    
    Args:
        prompt (str): User's message/question
        
    Returns:
        str: Response from Gemini API
    """
    try:
        if not prompt or not prompt.strip():
            return "Maaf, pesan tidak boleh kosong."
        
        # Generate content from Gemini
        response = model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.7,
                top_p=0.95,
                top_k=40,
            )
        )
        
        # Extract text from response
        if response.text:
            return response.text
        else:
            return "Maaf, tidak ada respons dari AI. Silakan coba lagi."
            
    except Exception as e:
        logger.error(f"Error calling Gemini API: {str(e)}")
        return f"Maaf, terjadi kesalahan: {str(e)}"