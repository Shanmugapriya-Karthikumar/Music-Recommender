# Project Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                      Frontend (Streamlit Web UI)                    │
│                      (http://localhost:8501)                        │
└─────────────────────┬───────────────────────────────────────────────┘
                      │ HTTP Requests (JSON)
                      ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    Backend REST API (Flask)                         │
│                    (http://localhost:5000)                          │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │ API Endpoints                                                  │ │
│  │ - /api/detect/text                                           │ │
│  │ - /api/detect/image                                          │ │
│  │ - /api/detect/multimodal                                     │ │
│  │ - /api/recommendations                                       │ │
│  │ - /api/playlist                                              │ │
│  │ - /api/feedback                                              │ │
│  └────────────────────────────────────────────────────────────────┘ │
└─────────────────────┬───────────────────────────────────────────────┘
                      │
         ┌────────────┴────────────┬──────────────────┐
         ▼                         ▼                  ▼
    ┌────────────┐          ┌─────────────┐    ┌──────────────┐
    │   Emotion  │          │    Music    │    │  User Session│
    │  Detector  │          │ Recommender │    │  Management  │
    └────────────┘          └─────────────┘    └──────────────┘
         │                         │
    ┌────┴─────────────┐      ┌────┴──────────────┐
    ▼                  ▼      ▼                   ▼
┌─────────┐      ┌──────────┐  ┌──────────┐  ┌────────────┐
│ Facial  │      │   Text   │  │ Recommendation │ │ Playlist  │
│ Emotion │      │ Sentiment│  │  Engine   │  │ Generator │
│Detector │      │Analyzer  │  └──────────┘  └────────────┘
└─────────┘      └──────────┘
     │                │
     │                │
  OpenCV, PyTorch     │
                   Transformers
                   (DistilBERT)
                      │
                      ▼
                ┌──────────────┐
                │ Music Database│
                │ (songs_db.json)│
                └──────────────┘
```

## Component Architecture

### 1. Frontend (Streamlit)
**Location**: `frontend/app.py`

**Responsibilities**:
- User interface for emotion detection
- Image upload and webcam interface
- Display recommendations and playlists
- User feedback collection
- Session and analytics dashboard

**Technologies**:
- Streamlit (web framework)
- Requests (HTTP client)
- Pandas (data handling)
- Pillow (image processing)

### 2. Backend API (Flask)
**Location**: `backend/api.py`

**Responsibilities**:
- REST API endpoints
- Request validation
- Response formatting
- Session management
- Error handling and logging

**Key Endpoints**:
```
POST   /api/detect/text          → Detect emotion from text
POST   /api/detect/image         → Detect emotion from image
POST   /api/detect/multimodal    → Detect emotion from both
POST   /api/recommendations      → Get song recommendations
POST   /api/playlist             → Generate playlist
POST   /api/feedback             → Record user feedback
GET    /api/session/<user_id>    → Get user session info
GET    /api/songs                → List all songs
GET    /api/emotions             → List supported emotions
GET    /health                   → Health check
```

### 3. Emotion Detection Module
**Location**: `backend/emotion_detector.py`

**Classes**:

#### FacialEmotionDetector
- Detects emotions from facial expressions
- Uses OpenCV for face detection
- Maps emotions to 7 categories
- Returns confidence scores

```python
detector = FacialEmotionDetector()
result = detector.detect_emotion_from_image(image)
# Returns: {emotion, confidence, faces_detected}
```

#### TextSentimentAnalyzer
- Analyzes sentiment from text
- Uses DistilBERT transformer model
- Falls back to keyword-based analysis
- Maps sentiment to emotion

```python
analyzer = TextSentimentAnalyzer()
result = analyzer.analyze_emotion(text)
# Returns: {emotion, confidence, raw_sentiment}
```

#### MultimodalEmotionDetector
- Combines facial and text emotion detection
- Creates emotion-to-mood mapping
- Weighted averaging of results
- Returns combined emotion

```python
detector = MultimodalEmotionDetector()
result = detector.detect_emotion(image_data, text_data)
# Returns: {combined_emotion, confidence, moods}
```

### 4. Music Recommendation Module
**Location**: `backend/music_recommender.py`

**Classes**:

#### MusicDatabase
- Manages song collection
- Search by mood and energy
- Song scoring and filtering

```python
db = MusicDatabase()
songs = db.search_by_mood('happy', limit=10)
```

#### RecommendationEngine
- Calculates song recommendation scores
- Tracks user history
- Generates personalized recommendations
- Maps emotions to moods

```python
engine = RecommendationEngine()
recs = engine.get_personalized_recommendations(emotion, user_profile)
```

#### PlaylistGenerator
- Creates emotion-based playlists
- Creates discovery/exploration playlists
- Calculates playlist metadata

```python
generator = PlaylistGenerator(engine)
playlist = generator.create_emotion_playlist('happy', duration_minutes=30)
```

### 5. Data Layer

#### songs_database.json
```json
[
  {
    "id": 1,
    "title": "Song Title",
    "artist": "Artist Name",
    "mood": ["happy", "energetic"],
    "energy": 0.9,    // 0.0-1.0
    "valence": 0.95   // 0.0-1.0
  }
]
```

#### emotion_mappings.json
```json
{
  "emotion_moods": {
    "happy": ["upbeat", "energetic", "cheerful", "positive"],
    "sad": ["melancholic", "slow", "emotional", "tender"]
  },
  "mood_energy_map": { ... },
  "emotion_colors": { ... }
}
```

## Data Flow

### Text Emotion Detection Flow

```
User Input (Text)
    ↓
TextSentimentAnalyzer
    ↓
DistilBERT Model
    ↓
Sentiment Result (POSITIVE/NEGATIVE)
    ↓
Map to Emotion (happy/sad/neutral)
    ↓
Return with Confidence Score
```

### Recommendation Flow

```
Detected Emotion {happy, 0.85}
    ↓
Get Moods for Emotion ["upbeat", "energetic", ...]
    ↓
MusicDatabase.search_by_mood()
    ↓
Score Each Song Based On:
  - Mood matches (40%)
  - Direct emotion match (30%)
  - Energy/Valence match (20%)
  - Freshness/Diversity (10%)
    ↓
Sort by Score
    ↓
Return Top N Recommendations
```

### Playlist Generation Flow

```
Select Emotion & Duration
    ↓
Generate Recommendations
    ↓
Calculate Total Duration
    ↓
Arrange Songs
    ↓
Create Playlist Metadata
    ↓
Return Playlist Object
```

## Key Algorithms

### Song Scoring Algorithm

```python
score = 0.0

# Mood matching (40%)
mood_matches = count(song_moods ∩ emotion_moods)
mood_score = (mood_matches / len(emotion_moods)) * 100
score += mood_score * 0.4

# Direct emotion match (30%)
if emotion in song_moods:
    score += 30

# Energy/Valence match (20%)
if emotion in [happy, surprise]:
    score += song.energy * 20
else if emotion in [sad, fear]:
    score += (1 - song.energy) * 20
else:
    score += 10

# Diversity bonus (10%)
if song_id not in user_history:
    score += 10
```

### Multimodal Emotion Combination

```python
emotions = [facial_emotion, text_emotion]
confidences = [facial_confidence, text_confidence]

combined_emotion = most_common(emotions)
combined_confidence = mean(confidences)
moods = emotion_to_moods(combined_emotion)
```

## Performance Considerations

### Model Performance
- **Facial Detection**: ~50-100ms per image (CPU)
- **Text Analysis**: ~200-500ms per text (CPU)
- **Song Scoring**: ~10-50ms for 25 songs

### Optimization Strategies
1. **Caching**
   - Cache user profiles
   - Cache recommendation scores
   - Cache model predictions

2. **Batch Processing**
   - Process multiple songs together
   - Batch image analysis

3. **Model Efficiency**
   - Use DistilBERT instead of BERT
   - Quantize models for smaller size
   - Use ONNX for optimization

## Scalability Considerations

### Current Limitations
- In-memory session storage (lost on restart)
- Single API instance
- No database persistence
- No distributed caching

### Production Improvements
1. **Database**
   - Migrate to PostgreSQL for persistence
   - Index song attributes for fast search
   - Cache frequently accessed data

2. **APIs**
   - Load balancing with multiple API instances
   - API rate limiting
   - Request queuing

3. **ML Models**
   - Model serving with TensorFlow Serving
   - GPU acceleration
   - Model versioning and A/B testing

4. **Frontend**
   - CDN for static assets
   - Session management with Redis
   - Real-time updates with WebSocket

## Technology Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| Frontend | Streamlit | 1.28+ |
| Backend | Flask | 2.3+ |
| ML - NLP | Transformers | 4.30+ |
| ML - CV | OpenCV, PyTorch | Latest |
| Database | JSON (File) | - |
| Data Processing | Pandas | 2.0+ |
| HTTP | Requests | 2.31+ |

## Testing Architecture

```
├── Unit Tests
│   ├── test_emotion_detector.py
│   │   ├── TestTextSentimentAnalyzer
│   │   ├── TestFacialEmotionDetector
│   │   └── TestMultimodalEmotionDetector
│   └── test_music_recommender.py
│       ├── TestMusicDatabase
│       ├── TestRecommendationEngine
│       └── TestPlaylistGenerator
│
├── Integration Tests
│   ├── API endpoint tests
│   ├── Emotion-to-recommendation flow
│   └── Playlist generation flow
│
└── End-to-End Tests
    ├── Frontend-Backend integration
    ├── Full recommendation flow
    └── User session management
```

## Future Architecture Improvements

1. **Microservices**
   - Separate emotion detection service
   - Separate recommendation service
   - Separate playlist service

2. **Real-time Processing**
   - WebSocket for live emotion tracking
   - Streaming recommendations
   - Real-time analytics

3. **Advanced ML**
   - Multi-label emotion detection
   - Emotion intensity scoring
   - Temporal emotion patterns

4. **Integration**
   - Spotify API integration
   - Music streaming service integration
   - Social features (friend recommendations)

---

For implementation details, see individual module documentation in the code.
