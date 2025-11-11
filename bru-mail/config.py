"""
Configuration file for Email Agent
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file from the application directory
# Try multiple locations to ensure we find it
app_dir = Path(__file__).parent
env_file = app_dir / '.env'

# If not found, try absolute path
if not env_file.exists():
    env_file = Path('/opt/bru-mail/.env')

load_dotenv(dotenv_path=env_file, override=True)

# IMAP Configuration
IMAP_SERVER = os.getenv("IMAP_SERVER", "imap.gmail.com")
IMAP_PORT = int(os.getenv("IMAP_PORT", "993"))
EMAIL_USERNAME = os.getenv("EMAIL_USERNAME", "")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD", "")  # Use app password for Gmail

# LLM Provider Configuration
# Options: "ollama", "groq", "gemini", "none"
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq")  # Default to Groq API

# Ollama Configuration (for local LLMs)
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")  # Options: llama3.2, mistral, qwen2.5, etc.

# Groq API Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")  # Matches Groq Playground common model

# Gemini API Configuration (optional)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

# Email Processing Configuration
MAX_EMAILS_TO_PROCESS = int(os.getenv("MAX_EMAILS_TO_PROCESS", "50"))
SUMMARY_LIMIT = int(os.getenv("SUMMARY_LIMIT", "1000"))  # Max chars in body for summarization

# Report Configuration
REPORT_FORMAT = os.getenv("REPORT_FORMAT", "json")  # Options: json, csv, txt
REPORT_OUTPUT_DIR = os.getenv("REPORT_OUTPUT_DIR", "reports")

