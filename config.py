"""
Configuration module for the emotion-based music recommender
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
env_path = Path(__file__).parent / '.env'
if env_path.exists():
    load_dotenv(env_path)

# Base paths
BASE_DIR = Path(__file__).parent
BACKEND_DIR = BASE_DIR / 'backend'
FRONTEND_DIR = BASE_DIR / 'frontend'
DATA_DIR = BASE_DIR / 'data'
MODELS_DIR = BASE_DIR / 'models'

# Flask Configuration
FLASK_ENV = os.getenv('FLASK_ENV', 'development')
FLASK_DEBUG = FLASK_ENV == 'development'

# API Configuration
API_HOST = os.getenv('API_HOST', '0.0.0.0')
API_PORT = int(os.getenv('API_PORT', 5000))

# Database Configuration
DATABASE_PATH = os.getenv('DATABASE_PATH', DATA_DIR / 'songs_database.json')
EMOTION_MAPPINGS_PATH = os.getenv('EMOTION_MAPPINGS_PATH', DATA_DIR / 'emotion_mappings.json')

# Model Configuration
FACE_DETECTION_MODEL = os.getenv('FACE_DETECTION_MODEL', 'haarcascade')
SENTIMENT_MODEL = os.getenv(
    'SENTIMENT_MODEL',
    'distilbert-base-uncased-finetuned-sst-2-english'
)

# Feature Flags
ENABLE_FACIAL_DETECTION = os.getenv('ENABLE_FACIAL_DETECTION', 'True').lower() == 'true'
ENABLE_TEXT_ANALYSIS = os.getenv('ENABLE_TEXT_ANALYSIS', 'True').lower() == 'true'
ENABLE_WEBCAM = os.getenv('ENABLE_WEBCAM', 'True').lower() == 'true'

# Recommendation Configuration
MAX_RECOMMENDATIONS = int(os.getenv('MAX_RECOMMENDATIONS', 20))
MIN_CONFIDENCE = float(os.getenv('MIN_CONFIDENCE', 0.3))

# Logging Configuration
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = os.getenv('LOG_FILE', BASE_DIR / 'logs' / 'app.log')

# Create necessary directories
for directory in [DATA_DIR, MODELS_DIR, Path(LOG_FILE).parent]:
    directory.mkdir(parents=True, exist_ok=True)

# Supported emotions
EMOTIONS = ['happy', 'sad', 'angry', 'fear', 'surprise', 'disgust', 'neutral']

# Emotion colors for visualization
EMOTION_COLORS = {
    'happy': '#FFD700',
    'sad': '#4169E1',
    'angry': '#FF0000',
    'fear': '#8B008B',
    'surprise': '#FF69B4',
    'disgust': '#556B2F',
    'neutral': '#808080'
}

# Streamlit Configuration
STREAMLIT_CONFIG = {
    'client.showErrorDetails': True,
    'logger.level': 'info',
    'client.toolbarMode': 'developer'
}
