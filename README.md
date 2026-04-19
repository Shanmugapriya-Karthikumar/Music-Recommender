# 🎵 Emotion-Based Music Recommender

An AI-powered application that detects user emotions through facial expressions or text input and recommends personalized music accordingly.

## ✨ Features

- **Multi-Modal Emotion Detection**
  - 📷 Facial Expression Recognition (using OpenCV and deep learning)
  - 💬 Text Sentiment Analysis (using transformers)
  - 🎬 Webcam real-time emotion tracking

- **Intelligent Music Recommendations**
  - 🎵 Smart song matching based on mood characteristics
  - 📚 Comprehensive music database with emotion tags
  - 🎯 Personalized recommendations based on user history
  - ⭐ Feedback system to improve recommendations

- **Playlist Generation**
  - 🎧 Emotion-specific playlists
  - 🔍 Discovery mode for exploring new music
  - ⏱️ Customizable playlist duration

- **User Personalization**
  - 👤 User profiles and preferences
  - 📊 Listening history tracking
  - 📈 Mood pattern analysis

## 🏗️ Project Structure

```
emotion-music-recommender/
├── backend/                          # Flask API backend
│   ├── api.py                       # REST API endpoints
│   ├── emotion_detector.py          # Emotion detection models
│   ├── music_recommender.py         # Recommendation engine
│   └── requirements.txt             # Backend dependencies
│
├── frontend/                         # Streamlit web application
│   ├── app.py                       # Main UI
│   └── requirements.txt             # Frontend dependencies
│
├── data/                            # Data files
│   ├── songs_database.json         # Music database
│   └── emotion_mappings.json       # Emotion configurations
│
├── tests/                           # Unit tests
│   ├── test_emotion_detector.py    # Emotion detection tests
│   └── test_music_recommender.py   # Recommendation tests
│
├── models/                          # Pre-trained models
├── .env.example                     # Environment template
├── .github/                         # GitHub configuration
└── README.md                        # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip or conda
- (Optional) GPU support for faster model inference

### Installation

1. **Clone and navigate to the project:**
   ```bash
   cd emotion-music-recommender
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install backend dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   cd ..
   ```

4. **Install frontend dependencies:**
   ```bash
   cd frontend
   pip install -r requirements.txt
   cd ..
   ```

5. **Configure environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

### Running the Application

**Terminal 1: Start the Backend API**
```bash
python backend/api.py
```
The API will start at `http://localhost:5000`

**Terminal 2: Start the Frontend**
```bash
streamlit run frontend/app.py
```
The Streamlit app will open at `http://localhost:8501`

## 📖 Usage

### Emotion Detection

#### Text Input
1. Navigate to "Emotion Detection" → "Text Analysis"
2. Enter how you're feeling in plain text
3. Click "Analyze Text" to detect the emotion
4. Get instant music recommendations

#### Image Upload
1. Go to "Emotion Detection" → "Image Analysis"
2. Upload an image or provide a URL
3. The system analyzes facial expressions
4. Receive personalized song recommendations

#### Webcam
1. Select "Emotion Detection" → "Webcam"
2. Allow camera access
3. Real-time emotion detection from your facial expressions

### Music Recommendations

1. **Direct Emotion Selection:**
   - Go to "Get Recommendations"
   - Select an emotion (happy, sad, angry, etc.)
   - Choose number of recommendations (1-20)
   - View personalized songs with scores

2. **Playlist Creation:**
   - Navigate to "Create Playlist"
   - Select emotion and duration
   - Choose between emotion or discovery mode
   - Generate and view the complete playlist

### Feedback & Personalization

- Rate recommended songs (1-5 stars)
- Provide feedback to improve future recommendations
- Track your listening history and mood patterns

## 🔌 API Endpoints

### Emotion Detection
- `POST /api/detect/text` - Detect emotion from text
- `POST /api/detect/image` - Detect emotion from image
- `POST /api/detect/multimodal` - Combine image and text analysis

### Recommendations
- `POST /api/recommendations` - Get music recommendations
- `GET /api/songs` - List all available songs
- `POST /api/playlist` - Create a themed playlist

### User Management
- `GET /api/session/<user_id>` - Get user session
- `POST /api/feedback` - Submit song feedback

### Utilities
- `GET /health` - API health check
- `GET /api/emotions` - List supported emotions

## 🎯 Emotion Mapping

The system maps emotions to specific music characteristics:

| Emotion | Characteristics | Energy Level | Suggested Mood |
|---------|-----------------|--------------|----------------|
| Happy | Upbeat, cheerful | High (0.8-1.0) | Energetic |
| Sad | Melancholic, tender | Low (0.1-0.6) | Slow, emotional |
| Angry | Intense, aggressive | High (0.7-1.0) | Powerful |
| Fear | Dark, suspenseful | Medium-High (0.5-0.9) | Mysterious |
| Surprise | Exciting, dynamic | High (0.7-1.0) | Upbeat |
| Disgust | Dark, intense | High (0.6-0.9) | Aggressive |
| Neutral | Balanced, calm | Medium (0.3-0.7) | Relaxing |

## 🤖 Machine Learning Models

### Emotion Detection
- **Facial Expression Recognition**: OpenCV + Pre-trained CNN
  - Detects 7 emotion categories
  - Works with images and video feeds
  
- **Text Sentiment Analysis**: DistilBERT
  - Fine-tuned for sentiment classification
  - Supports custom vocabulary learning

### Recommendation Algorithm
- **Content-Based Filtering**: Matches moods and energy levels
- **Collaborative Filtering**: Learns from user ratings
- **Hybrid Approach**: Combines both methods for best results

## 📊 Database Schema

### Songs Database
```json
{
  "id": 1,
  "title": "Song Title",
  "artist": "Artist Name",
  "mood": ["happy", "energetic"],
  "energy": 0.9,      // 0.0-1.0
  "valence": 0.95     // 0.0-1.0
}
```

## 🧪 Testing

Run the test suite:

```bash
# Test emotion detector
python -m pytest tests/test_emotion_detector.py -v

# Test music recommender
python -m pytest tests/test_music_recommender.py -v

# Run all tests
python -m pytest tests/ -v
```

## 🔐 Privacy & Security

- **Local Processing**: Emotion detection runs locally without sending images to external servers
- **User Data**: Session data stored in memory (not persisted by default)
- **Optional Persistence**: Configure redis/database for user history persistence

## 🚀 Advanced Features

### Personalization
- Learn user music preferences over time
- Adjust recommendations based on listening history
- Support for genre and artist preferences

### Analytics
- Track mood patterns throughout the day/week/month
- Visualize listening habits
- Generate mood reports

### Integration
- Spotify API integration (optional)
- Apple Music support (future)
- Custom music source integration

## 🛠️ Configuration

Edit `.env` file to customize:
```env
# API Settings
FLASK_ENV=development
API_HOST=0.0.0.0
API_PORT=5000

# Model Settings
FACE_DETECTION_MODEL=haarcascade
SENTIMENT_MODEL=distilbert-base-uncased-finetuned-sst-2-english

# Features
ENABLE_FACIAL_DETECTION=True
ENABLE_TEXT_ANALYSIS=True
ENABLE_WEBCAM=True
```

## 📈 Performance Optimization

### For CPU-Only Systems
- Use reduced model sizes (DistilBERT)
- Batch process multiple requests
- Cache model predictions

### For GPU Systems
- Set PyTorch to use CUDA
- Increase batch size for faster inference
- Enable TorchScript compilation

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check if port 5000 is in use
netstat -ano | findstr :5000

# Use different port
import os
os.environ['API_PORT'] = '5001'
```

### Emotion detection not working
- Ensure OpenCV and torch are properly installed
- Check webcam permissions
- Verify model files are present

### Slow recommendations
- Reduce database size for testing
- Implement caching for frequent queries
- Use lighter models for real-time performance

## 📚 Dependencies

**Backend:**
- Flask 2.3+ - Web framework
- PyTorch 2.0+ - Deep learning
- Transformers 4.30+ - NLP models
- OpenCV 4.8+ - Image processing

**Frontend:**
- Streamlit 1.28+ - Web UI
- Pandas 2.0+ - Data processing
- Plotly 5.16+ - Visualization

See `requirements.txt` in backend/ and frontend/ for complete lists.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- OpenCV community for computer vision models
- Hugging Face for transformer models
- Streamlit for the beautiful UI framework
- Flask community for the robust web framework

## 📞 Support

For issues, questions, or suggestions:
1. Check existing GitHub issues
2. Create a new issue with detailed description
3. Contact: [your-email@example.com]

## 🔮 Future Roadmap

- [ ] Spotify API integration
- [ ] Real-time playlist generation
- [ ] Multi-user support with cloud storage
- [ ] Mobile app support
- [ ] More emotion categories
- [ ] Advanced mood analytics
- [ ] Collaborative playlists
- [ ] Voice emotion detection

---

**Made with ❤️ for music lovers and AI enthusiasts**
