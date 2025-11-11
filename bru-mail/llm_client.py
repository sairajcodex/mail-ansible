"""
LLM Client Module
Supports multiple LLM providers: Ollama (local) and Gemini (cloud/free tier)
"""
import requests
import json
from typing import Optional
import logging
import os

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class OllamaClient:
    """Client for Ollama (local LLM)"""
    
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3.2"):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self._check_connection()
    
    def _check_connection(self):
        """Check if Ollama is running"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                logger.info(f"Connected to Ollama at {self.base_url}")
                # Check if model is available
                models = [m.get("name", "") for m in response.json().get("models", [])]
                if not any(self.model in m for m in models):
                    logger.warning(f"Model {self.model} may not be available. Available models: {models}")
            else:
                logger.error(f"Ollama connection failed: {response.status_code}")
        except Exception as e:
            logger.error(f"Cannot connect to Ollama: {e}")
            logger.info("Make sure Ollama is installed and running: https://ollama.ai")
    
    def generate(self, prompt: str, max_tokens: int = 500) -> str:
        """Generate response from Ollama"""
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "num_predict": max_tokens,
                    "temperature": 0.7
                }
            }
            
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=120
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("response", "").strip()
            else:
                logger.error(f"Ollama API error: {response.status_code} - {response.text}")
                return ""
        except Exception as e:
            logger.error(f"Failed to generate with Ollama: {e}")
            return ""


class GeminiClient:
    """Client for Google Gemini API (free tier)"""
    
    def __init__(self, api_key: str, model: str = "gemini-1.5-flash"):
        if not GEMINI_AVAILABLE:
            raise ImportError("google-generativeai package not installed. Run: pip install google-generativeai")
        
        if not api_key:
            raise ValueError("Gemini API key is required")
        
        self.api_key = api_key
        self.model_name = model
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model)
        logger.info(f"Initialized Gemini client with model: {model}")
    
    def generate(self, prompt: str, max_tokens: int = 500) -> str:
        """Generate response from Gemini"""
        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    max_output_tokens=max_tokens,
                    temperature=0.7
                )
            )
            return response.text.strip()
        except Exception as e:
            logger.error(f"Failed to generate with Gemini: {e}")
            return ""


class LLMClientFactory:
    """Factory to create appropriate LLM client"""
    
    @staticmethod
    def create_client(provider: str, **kwargs):
        """Create LLM client based on provider"""
        if provider == "ollama":
            return OllamaClient(
                base_url=kwargs.get("base_url", "http://localhost:11434"),
                model=kwargs.get("model", "llama3.2")
            )
        elif provider == "groq":
            api_key = kwargs.get("api_key")
            model = kwargs.get("model", "llama3-70b-8192")
            return GroqClient(api_key=api_key, model=model)
        elif provider == "gemini":
            api_key = kwargs.get("api_key")
            if not api_key:
                raise ValueError("GEMINI_API_KEY is required for Gemini provider")
            return GeminiClient(
                api_key=api_key,
                model=kwargs.get("model", "gemini-1.5-flash")
            )
        elif provider == "none":
            logger.info("No LLM provider selected, categorization will use rules only")
            return None
        else:
            raise ValueError(f"Unknown LLM provider: {provider}")


class GroqClient:
    """Client for Groq API (OpenAI-compatible Chat Completions)"""

    def __init__(self, api_key: Optional[str], model: str = "llama3-70b-8192"):
        if not api_key:
            # Allow reading from env to simplify usage
            api_key = os.getenv("GROQ_API_KEY", "")
        if not api_key:
            raise ValueError("GROQ_API_KEY is required for Groq provider")
        self.api_key = api_key
        self.model = model
        logger.info(f"Initialized Groq client with model: {model}")

    def generate(self, prompt: str, max_tokens: int = 500) -> str:
        """Generate response from Groq Chat Completions API"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            }
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": "You are a concise assistant."},
                    {"role": "user", "content": prompt},
                ],
                "max_tokens": max_tokens,
                "temperature": 0.7,
            }
            resp = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=60)
            if resp.status_code != 200:
                logger.error(f"Groq API error: {resp.status_code} - {resp.text}")
                return ""
            data = resp.json()
            content = (
                data.get("choices", [{}])[0]
                .get("message", {})
                .get("content", "")
            )
            return (content or "").strip()
        except Exception as e:
            logger.error(f"Failed to generate with Groq: {e}")
            return ""

