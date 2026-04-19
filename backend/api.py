"""
Flask API for Emotion-Based Music Recommender
Provides REST endpoints for emotion detection and music recommendations
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
from datetime import datetime
import sys
from pathlib import Path

# Add backend directory to path
sys.path.insert(0, str(Path(__file__).parent))

from emotion_detector import MultimodalEmotionDetector, FacialEmotionDetector, TextSentimentAnalyzer
from music_recommender import RecommendationEngine, PlaylistGenerator
import base64
from io import BytesIO
from PIL import Image
import traceback

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Initialize components
emotion_detector = MultimodalEmotionDetector()
recommendation_engine = RecommendationEngine()
playlist_generator = PlaylistGenerator(recommendation_engine)

# Store active sessions
sessions = {}


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })


@app.route('/api/emotions', methods=['GET'])
def get_emotions():
    """Get list of supported emotions"""
    emotions = ['happy', 'sad', 'angry', 'fear', 'surprise', 'disgust', 'neutral']
    return jsonify({
        'emotions': emotions,
        'count': len(emotions)
    })


@app.route('/api/detect/text', methods=['POST'])
def detect_emotion_from_text():
    """
    Detect emotion from text input
    
    Request JSON:
    {
        "text": "I'm feeling great today!",
        "user_id": "user123" (optional)
    }
    """
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        user_id = data.get('user_id', 'anonymous')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        # Detect emotion
        result = emotion_detector.text_analyzer.analyze_emotion(text)
        
        # Store in session
        if user_id not in sessions:
            sessions[user_id] = {
                'created_at': datetime.now().isoformat(),
                'emotion_history': [],
                'recommendations': None
            }
        
        sessions[user_id]['emotion_history'].append({
            'emotion': result.get('emotion'),
            'confidence': result.get('confidence'),
            'timestamp': datetime.now().isoformat(),
            'source': 'text'
        })
        
        return jsonify({
            'success': True,
            'emotion_detection': result,
            'user_id': user_id,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({'error': str(e), 'traceback': traceback.format_exc()}), 500


@app.route('/api/detect/image', methods=['POST'])
def detect_emotion_from_image():
    """
    Detect emotion from image
    
    Request JSON:
    {
        "image": "base64_encoded_image_or_file_path",
        "user_id": "user123" (optional)
    }
    """
    try:
        data = request.get_json()
        image_data = data.get('image')
        user_id = data.get('user_id', 'anonymous')
        
        if not image_data:
            # Check if image was uploaded as file
            if 'file' in request.files:
                image_file = request.files['file']
                image = Image.open(image_file.stream)
                image_data = image
            else:
                return jsonify({'error': 'No image provided'}), 400
        else:
            # Try to decode base64
            try:
                image_bytes = base64.b64decode(image_data)
                image_data = Image.open(BytesIO(image_bytes))
            except Exception:
                # Assume it's a file path
                pass
        
        # Detect emotion
        result = emotion_detector.facial_detector.detect_emotion_from_image(image_data)
        
        # Store in session
        if user_id not in sessions:
            sessions[user_id] = {
                'created_at': datetime.now().isoformat(),
                'emotion_history': [],
                'recommendations': None
            }
        
        sessions[user_id]['emotion_history'].append({
            'emotion': result.get('emotion'),
            'confidence': result.get('confidence'),
            'timestamp': datetime.now().isoformat(),
            'source': 'facial'
        })
        
        return jsonify({
            'success': True,
            'emotion_detection': result,
            'user_id': user_id,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({'error': str(e), 'traceback': traceback.format_exc()}), 500


@app.route('/api/detect/multimodal', methods=['POST'])
def detect_emotion_multimodal():
    """
    Detect emotion from both image and text
    
    Request JSON:
    {
        "image": "base64_encoded_image" (optional),
        "text": "text input" (optional),
        "user_id": "user123" (optional)
    }
    """
    try:
        data = request.get_json() or {}
        image_data = data.get('image')
        text_data = data.get('text')
        user_id = data.get('user_id', 'anonymous')
        
        if not image_data and not text_data:
            return jsonify({'error': 'No image or text provided'}), 400
        
        # Process image if provided
        if image_data:
            try:
                image_bytes = base64.b64decode(image_data)
                image_data = Image.open(BytesIO(image_bytes))
            except Exception:
                image_data = None
        
        # Detect emotion
        result = emotion_detector.detect_emotion(image_data, text_data)
        
        # Store in session
        if user_id not in sessions:
            sessions[user_id] = {
                'created_at': datetime.now().isoformat(),
                'emotion_history': [],
                'recommendations': None
            }
        
        sessions[user_id]['emotion_history'].append({
            'emotion': result.get('combined_emotion'),
            'confidence': result.get('confidence'),
            'timestamp': datetime.now().isoformat(),
            'source': 'multimodal'
        })
        sessions[user_id]['current_emotion'] = result.get('combined_emotion')
        
        return jsonify({
            'success': True,
            'emotion_detection': result,
            'user_id': user_id,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({'error': str(e), 'traceback': traceback.format_exc()}), 500


@app.route('/api/recommendations', methods=['POST'])
def get_recommendations():
    """
    Get music recommendations based on emotion
    
    Request JSON:
    {
        "emotion": "happy",
        "num_recommendations": 5,
        "user_id": "user123" (optional)
    }
    """
    try:
        data = request.get_json()
        emotion = data.get('emotion', 'neutral')
        num_recommendations = data.get('num_recommendations', 5)
        user_id = data.get('user_id', 'anonymous')
        
        # Get recommendations
        recommendations = recommendation_engine.get_personalized_recommendations(
            emotion,
            num_recommendations=num_recommendations
        )
        
        # Store recommendations in session
        if user_id not in sessions:
            sessions[user_id] = {
                'created_at': datetime.now().isoformat(),
                'emotion_history': [],
                'recommendations': None
            }
        
        sessions[user_id]['recommendations'] = {
            'emotion': emotion,
            'songs': recommendations,
            'timestamp': datetime.now().isoformat()
        }
        
        return jsonify({
            'success': True,
            'emotion': emotion,
            'recommendations': recommendations,
            'count': len(recommendations),
            'user_id': user_id,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({'error': str(e), 'traceback': traceback.format_exc()}), 500


@app.route('/api/playlist', methods=['POST'])
def create_playlist():
    """
    Create an emotion-based playlist
    
    Request JSON:
    {
        "emotion": "happy",
        "duration_minutes": 30,
        "playlist_name": "Happy Vibes",
        "type": "emotion" or "discovery",
        "user_id": "user123" (optional)
    }
    """
    try:
        data = request.get_json()
        emotion = data.get('emotion', 'neutral')
        duration_minutes = data.get('duration_minutes', 30)
        playlist_name = data.get('playlist_name')
        playlist_type = data.get('type', 'emotion')
        user_id = data.get('user_id', 'anonymous')
        
        if playlist_type == 'discovery':
            exploration_level = data.get('exploration_level', 0.5)
            playlist = playlist_generator.create_discovery_playlist(emotion, exploration_level)
        else:
            playlist = playlist_generator.create_emotion_playlist(
                emotion, duration_minutes, playlist_name
            )
        
        return jsonify({
            'success': True,
            'playlist': playlist,
            'user_id': user_id,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({'error': str(e), 'traceback': traceback.format_exc()}), 500


@app.route('/api/session/<user_id>', methods=['GET'])
def get_session(user_id):
    """Get user session information"""
    session = sessions.get(user_id)
    
    if not session:
        return jsonify({'error': 'Session not found'}), 404
    
    return jsonify({
        'success': True,
        'user_id': user_id,
        'session': session,
        'emotion_history_count': len(session.get('emotion_history', []))
    })


@app.route('/api/feedback', methods=['POST'])
def submit_feedback():
    """
    Submit feedback on recommended songs
    
    Request JSON:
    {
        "user_id": "user123",
        "song_id": 1,
        "rating": 4.5,
        "feedback": "Great song!"
    }
    """
    try:
        data = request.get_json()
        user_id = data.get('user_id', 'anonymous')
        song_id = data.get('song_id')
        rating = data.get('rating')
        feedback = data.get('feedback', '')
        
        if song_id is None:
            return jsonify({'error': 'Song ID required'}), 400
        
        # Update user history
        recommendation_engine.update_user_history(user_id, song_id, rating)
        
        # Store feedback
        if user_id not in sessions:
            sessions[user_id] = {
                'created_at': datetime.now().isoformat(),
                'emotion_history': [],
                'recommendations': None
            }
        
        if 'feedback' not in sessions[user_id]:
            sessions[user_id]['feedback'] = []
        
        sessions[user_id]['feedback'].append({
            'song_id': song_id,
            'rating': rating,
            'feedback': feedback,
            'timestamp': datetime.now().isoformat()
        })
        
        return jsonify({
            'success': True,
            'message': 'Feedback recorded',
            'user_id': user_id,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({'error': str(e), 'traceback': traceback.format_exc()}), 500


@app.route('/api/songs', methods=['GET'])
def get_songs():
    """Get all available songs"""
    songs = recommendation_engine.db.get_all_songs()
    
    return jsonify({
        'success': True,
        'songs': songs,
        'count': len(songs)
    })


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    print("🎵 Emotion-Based Music Recommender API")
    print("=" * 50)
    print("Starting Flask server...")
    print("API Documentation: http://localhost:5000/api/docs (when available)")
    print("=" * 50)
    app.run(debug=False, host='0.0.0.0', port=5000, use_reloader=False, threaded=True)
