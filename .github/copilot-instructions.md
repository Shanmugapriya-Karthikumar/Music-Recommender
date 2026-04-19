<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

# 🎵 Emotion-Based Music Recommender - Copilot Instructions

## Project Overview

This is a complete AI-powered Emotion-Based Music Recommender system that:
- Detects user emotions through facial expressions (OpenCV) and text sentiment (transformers/BERT)
- Recommends personalized music based on detected mood
- Generates emotion-based playlists
- Tracks user preferences and listening history

## Project Structure

```
emotion-music-recommender/
├── backend/              # Flask REST API
│   ├── emotion_detector.py   # Facial and text emotion detection
│   ├── music_recommender.py  # Recommendation engine
│   ├── api.py               # Flask API endpoints
│   └── requirements.txt
├── frontend/            # Streamlit web UI
│   ├── app.py          # Main Streamlit application
│   └── requirements.txt
├── data/               # Data files
│   ├── songs_database.json
│   └── emotion_mappings.json
├── tests/              # Unit tests
├── run.py             # Main entry point
├── config.py          # Configuration
└── README.md          # Documentation
```

## Technology Stack

- **Frontend**: Streamlit (Python web framework)
- **Backend**: Flask (REST API)
- **ML/AI**: PyTorch, Transformers (DistilBERT), OpenCV
- **Database**: JSON files (can be upgraded to SQL)
- **Python Version**: 3.8+

## Key Components

### 1. Emotion Detection (backend/emotion_detector.py)
- `FacialEmotionDetector`: Uses OpenCV for face detection + emotion classification
- `TextSentimentAnalyzer`: Uses DistilBERT for sentiment analysis (maps to emotion)
- `MultimodalEmotionDetector`: Combines both modalities

Supported emotions: happy, sad, angry, fear, surprise, disgust, neutral

### 2. Music Recommendation (backend/music_recommender.py)
- `MusicDatabase`: Manages 25+ songs with mood and energy tags
- `RecommendationEngine`: Scores songs based on:
  - Mood matching (40%)
  - Direct emotion match (30%)
  - Energy/Valence match (20%)
  - Freshness bonus (10%)
- `PlaylistGenerator`: Creates themed playlists

### 3. REST API (backend/api.py)
Key endpoints:
- POST /api/detect/text - Text emotion detection
- POST /api/detect/image - Facial emotion detection
- POST /api/detect/multimodal - Combined detection
- POST /api/recommendations - Get song recommendations
- POST /api/playlist - Generate playlist
- POST /api/feedback - User feedback
- GET /api/songs - List all songs

### 4. Web UI (frontend/app.py)
Features:
- Text emotion analysis
- Image/webcam emotion detection
- Music recommendations display
- Playlist creation
- User feedback system
- Mood tracking dashboard

## Running the Application

### Quick Start
```bash
python run.py
```

This starts:
- Backend API on http://localhost:5000
- Frontend UI on http://localhost:8501

### Manual Start
```bash
# Terminal 1: Backend
python backend/api.py

# Terminal 2: Frontend
streamlit run frontend/app.py
```

## Installation Requirements

```bash
# Backend
pip install -r backend/requirements.txt

# Frontend
pip install -r frontend/requirements.txt
```

Key packages:
- flask, flask-cors
- torch, transformers, opencv-python
- streamlit, pandas, pillow

## Development Guidelines

### Code Style
- Use type hints for functions
- Document complex logic with docstrings
- Follow PEP 8 naming conventions
- Keep functions focused and modular

### Adding Features
1. **New Emotions**: Add to emotion_detector.py emotion_labels, add to emotion_mappings.json
2. **New Songs**: Add to data/songs_database.json with mood, energy, valence tags
3. **New API Endpoints**: Add to backend/api.py following existing patterns
4. **New UI Features**: Add to frontend/app.py using Streamlit components

### Testing
```bash
pytest tests/ -v
```

Test files:
- tests/test_emotion_detector.py
- tests/test_music_recommender.py

## Configuration

Default settings in `.env`:
- FLASK_ENV=development
- API_HOST=0.0.0.0
- API_PORT=5000
- ENABLE_FACIAL_DETECTION=True
- ENABLE_TEXT_ANALYSIS=True
- ENABLE_WEBCAM=True

## Known Limitations

1. **Emotion Detection**
   - Facial detection uses face cascade (simpler than modern CNNs)
   - Text analysis uses DistilBERT (not domain-specific)
   - No real-time emotion tracking over video

2. **Database**
   - Uses JSON files (no persistence between restarts)
   - Small song database (25 songs)
   - No user account system

3. **Performance**
   - Single-threaded API
   - No caching
   - All models loaded in memory

## Future Improvements

- [ ] Upgrade facial emotion detection with modern CNN
- [ ] Add Spotify API integration
- [ ] Migrate to proper database (PostgreSQL)
- [ ] Add real-time notification with WebSocket
- [ ] Implement user authentication
- [ ] Add mood analytics dashboard
- [ ] Support more music sources
- [ ] Mobile app support

## Important Notes

### For Copilot Assistance
When asking for help:
- Specify which module you're working on (emotion_detector, music_recommender, api, or frontend)
- Provide the specific error or desired feature
- Reference the architecture documentation if needed
- Test changes against existing unit tests

### Common Customizations
1. **To change song database**: Edit data/songs_database.json
2. **To adjust recommendation weights**: Edit RecommendationEngine._calculate_song_score()
3. **To add new API endpoint**: Follow pattern in backend/api.py
4. **To modify UI**: Edit frontend/app.py (Streamlit components)

### Debugging
- Check logs in terminal output
- Use browser developer tools for frontend
- API test endpoints: curl or Postman
- Streamlit debug mode enabled by default

## Documentation Files

- **README.md** - Main documentation and features
- **SETUP.md** - Installation and troubleshooting
- **API_DOCUMENTATION.md** - Complete API reference
- **ARCHITECTURE.md** - System architecture and design
- **This file** - Development guidelines

## Contact & Support

For questions about:
- Installation: See SETUP.md
- API endpoints: See API_DOCUMENTATION.md
- Architecture: See ARCHITECTURE.md
- Features: See README.md

---

**Project Status**: ✅ Complete and Ready to Use

**Last Updated**: April 2024
