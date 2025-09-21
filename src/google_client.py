"""
Google Gemini API client implementation.
"""
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

def initialize_gemini():
    """Initialize the Gemini API client."""
    api_key = os.getenv('GOOGLE_API_KEY')
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in environment variables")
    
    genai.configure(api_key=api_key)
    return genai.GenerativeModel('gemini-pro')

def generate_text(prompt: str) -> str:
    """
    Generate text using Gemini API.
    
    Args:
        prompt: The input prompt for generation.
        
    Returns:
        Generated text response.
    """
    model = initialize_gemini()
    response = model.generate_content(prompt)
    return response.text

def generate_chat(messages: list) -> str:
    """
    Have a chat conversation using Gemini API.
    
    Args:
        messages: List of message dictionaries with 'role' and 'content'.
        
    Returns:
        Model's response.
    """
    model = initialize_gemini()
    chat = model.start_chat()
    for message in messages:
        if message['role'] == 'user':
            response = chat.send_message(message['content'])
    return response.text