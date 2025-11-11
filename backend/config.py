import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', '19c55158922b1b4065e79ae4f8d710d0fae64de4662043db63dad19b84a8d347')
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///site.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = 'uploads'

    # Use a local LLM backend instead of an external API
    LLM_BACKEND = 'local'       # 'local' or 'api'
    LLM_MODEL_PATH = 'models/llama2-13b'  # local model dir or HF repo id
    LLM_DEVICE = 'cpu'         # 'cpu' or 'cuda'
    LLM_MAX_TOKENS = 2048
    LLM_TEMPERATURE = 0.7

    # Optional API fallback (keep None when using local LLM)
    OPENAI_API_KEY = None