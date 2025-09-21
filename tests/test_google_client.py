"""
Test cases for Gemini API client.
"""
import unittest
import sys
from unittest.mock import patch, MagicMock
from pathlib import Path

# Add the project root to the Python path
project_root = str(Path(__file__).parent.parent)
if project_root not in sys.path:
    sys.path.append(project_root)

from src.google_client import generate_text, generate_chat

class TestGeminiClient(unittest.TestCase):
    """Test cases for Gemini API functions."""
    
    @patch('google.generativeai.GenerativeModel')
    def test_generate_text(self, mock_model):
        """Test text generation."""
        # Setup mock
        mock_response = MagicMock()
        mock_response.text = "Generated response"
        mock_model.return_value.generate_content.return_value = mock_response
        
        # Test
        result = generate_text("Test prompt")
        self.assertEqual(result, "Generated response")

    @patch('google.generativeai.GenerativeModel')
    def test_generate_chat(self, mock_model):
        """Test chat generation."""
        # Setup mock
        mock_response = MagicMock()
        mock_response.text = "Chat response"
        mock_model.return_value.start_chat.return_value.send_message.return_value = mock_response
        
        # Test messages
        messages = [
            {"role": "user", "content": "Hello"},
            {"role": "assistant", "content": "Hi there"},
            {"role": "user", "content": "How are you?"}
        ]
        
        result = generate_chat(messages)
        self.assertEqual(result, "Chat response")

if __name__ == '__main__':
    unittest.main()