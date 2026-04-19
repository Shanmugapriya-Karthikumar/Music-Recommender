"""
API utilities and helpers
"""

from flask import jsonify
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def create_response(success=True, data=None, error=None, status_code=200):
    """
    Create a standardized JSON response
    
    Args:
        success: Whether the request was successful
        data: Response data
        error: Error message if any
        status_code: HTTP status code
        
    Returns:
        Tuple of (dict, status_code)
    """
    response = {
        'success': success,
        'timestamp': datetime.now().isoformat()
    }
    
    if data is not None:
        response['data'] = data
    
    if error is not None:
        response['error'] = error
    
    return jsonify(response), status_code


def validate_emotion(emotion):
    """Validate emotion string"""
    valid_emotions = ['happy', 'sad', 'angry', 'fear', 'surprise', 'disgust', 'neutral']
    return emotion.lower() in valid_emotions


def normalize_confidence(confidence):
    """Normalize confidence score to 0-1 range"""
    return max(0.0, min(1.0, float(confidence)))
