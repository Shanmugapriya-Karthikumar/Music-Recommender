# 🎵 Emotion-Based Music Recommender - Quick Reference Guide

## 🚀 Quick Start (5 minutes)

### 1. Install Dependencies
```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r backend/requirements.txt
pip install -r frontend/requirements.txt
```

### 2. Start Application
```bash
# Option A: Single command (recommended)
python run.py

# Option B: Manual (two terminals)
# Terminal 1:
python backend/api.py

# Terminal 2:
streamlit run frontend/app.py
```

### 3. Open Browser
- **UI**: http://localhost:8501
- **API**: http://localhost:5000

---

## 📋 API Quick Reference

### Emotion Detection

**Text**:
```bash
curl -X POST http://localhost:5000/api/detect/text \
  -H "Content-Type: application/json" \
  -d '{"text":"I am happy!", "user_id":"user1"}'
```

**Image**:
```bash
curl -X POST http://localhost:5000/api/detect/image \
  -H "Content-Type: application/json" \
  -d '{"image":"base64_encoded_image", "user_id":"user1"}'
```

### Get Recommendations

```bash
curl -X POST http://localhost:5000/api/recommendations \
  -H "Content-Type: application/json" \
  -d '{"emotion":"happy", "num_recommendations":5, "user_id":"user1"}'
```

### Create Playlist

```bash
curl -X POST http://localhost:5000/api/playlist \
  -H "Content-Type: application/json" \
  -d '{"emotion":"happy", "duration_minutes":30, "type":"emotion", "user_id":"user1"}'
```

### Submit Feedback

```bash
curl -X POST http://localhost:5000/api/feedback \
  -H "Content-Type: application/json" \
  -d '{"user_id":"user1", "song_id":1, "rating":4.5}'
```

---

## 🎯 Supported Emotions

| Emotion | Characteristics | Songs | Playlists |
|---------|-----------------|-------|-----------|
| 😊 Happy | Upbeat, Joyful | Walking on Sunshine, Levitating | ✅ Yes |
| 😢 Sad | Melancholic, Tender | Someone Like You, The Night We Met | ✅ Yes |
| 😠 Angry | Intense, Aggressive | Highway to Hell, Eye of the Tiger | ✅ Yes |
| 😨 Fear | Dark, Suspenseful | Enter Sandman | ✅ Yes |
| 😲 Surprise | Exciting, Dynamic | Don't Stop Me Now | ✅ Yes |
| 🤢 Disgust | Dark, Intense | (Limited) | ✅ Yes |
| 😐 Neutral | Balanced, Calm | Imagine, Wonderwall | ✅ Yes |

---

## 📁 Project Structure at a Glance

```
emotion-music-recommender/
├── backend/
│   ├── emotion_detector.py  ← Emotion detection logic
│   ├── music_recommender.py ← Recommendation engine
│   ├── api.py               ← REST API
│   └── requirements.txt
├── frontend/
│   ├── app.py              ← Web UI (Streamlit)
│   └── requirements.txt
├── data/
│   ├── songs_database.json  ← Songs with mood tags
│   └── emotion_mappings.json
├── tests/                   ← Unit tests
├── run.py                   ← Start everything
├── config.py                ← Configuration
├── README.md                ← Full documentation
├── SETUP.md                 ← Installation guide
├── API_DOCUMENTATION.md     ← API reference
├── ARCHITECTURE.md          ← System design
└── CONTRIBUTING.md          ← How to contribute
```

---

## 🐛 Troubleshooting

### "Backend connection refused"
- Wait 3 seconds after starting backend before starting frontend
- Check if port 5000 is in use: `netstat -ano | findstr :5000`
- Change port in backend/api.py line: `app.run(..., port=5001)`

### "Module not found"
```bash
# Reinstall dependencies
pip install --upgrade -r backend/requirements.txt
pip install --upgrade -r frontend/requirements.txt
```

### "Emotion detection not working"
- Ensure OpenCV and torch are installed correctly
- Check image format (JPG, PNG supported)
- Verify webcam permissions in browser

### "Slow performance"
- Use fewer recommendations
- Reduce database size
- Enable GPU if available

---

## 💻 Development Commands

### Run Tests
```bash
pytest tests/ -v                              # All tests
pytest tests/test_emotion_detector.py -v     # Emotion tests
pytest tests/test_music_recommender.py -v    # Recommendation tests
```

### Add New Song
1. Edit `data/songs_database.json`
2. Copy existing song entry and modify
3. Example:
```json
{
  "id": 26,
  "title": "New Song",
  "artist": "Artist Name",
  "mood": ["happy", "energetic"],
  "energy": 0.8,
  "valence": 0.85
}
```

### Modify Recommendation Weight
Edit `backend/music_recommender.py`, function `_calculate_song_score()`:
- Line with `score += mood_score * 0.4` (40% mood weight)
- Change values to adjust importance

### Add New API Endpoint
1. Open `backend/api.py`
2. Add new route:
```python
@app.route('/api/your-endpoint', methods=['POST'])
def your_endpoint():
    data = request.get_json()
    # Your logic here
    return jsonify({'success': True, 'data': result})
```

---

## 📊 Key Features

### Emotion Detection
- ✅ Text sentiment analysis (BERT)
- ✅ Facial expression recognition (OpenCV)
- ✅ Combined multimodal detection

### Music Recommendations
- ✅ Mood-based matching
- ✅ Energy level matching
- ✅ Freshness scoring (avoid repeats)
- ✅ User feedback integration

### Playlists
- ✅ Emotion-based playlists
- ✅ Duration-based generation
- ✅ Discovery mode for new music

### User Features
- ✅ Session tracking
- ✅ Rating system
- ✅ Feedback collection
- ✅ Preference learning

---

## 🔧 Configuration (in `.env`)

```env
# API Settings
FLASK_ENV=development
API_HOST=0.0.0.0
API_PORT=5000

# Model Settings
FACE_DETECTION_MODEL=haarcascade
SENTIMENT_MODEL=distilbert-base-uncased-finetuned-sst-2-english

# Features (True/False)
ENABLE_FACIAL_DETECTION=True
ENABLE_TEXT_ANALYSIS=True
ENABLE_WEBCAM=True
MAX_RECOMMENDATIONS=20
```

---

## 📚 Documentation

| File | Purpose |
|------|---------|
| README.md | Complete feature overview |
| SETUP.md | Installation & troubleshooting |
| API_DOCUMENTATION.md | All API endpoints & examples |
| ARCHITECTURE.md | System design & data flow |
| CONTRIBUTING.md | How to contribute |
| This file | Quick reference |

---

## 🎯 Usage Scenarios

### Scenario 1: Feel Happy, Get Music
1. Open http://localhost:8501
2. Select "Emotion Detection" → "Text Analysis"
3. Type: "I'm having an amazing day!"
4. Click "Analyze Text"
5. Get happy song recommendations
6. Rate them 👍

### Scenario 2: Create Workout Playlist
1. Go to "Create Playlist"
2. Select "angry" emotion
3. Set 45 minutes duration
4. Create playlist
5. See intense, energetic songs

### Scenario 3: Use Image Analysis
1. Select "Emotion Detection" → "Image Analysis"
2. Upload your selfie
3. System detects your mood
4. Recommendations adjust to your emotion

---

## 🚀 Next Steps

1. **Explore**: Try all features (text, image, playlists)
2. **Customize**: Edit song database with your music
3. **Extend**: Add new emotions or features
4. **Deploy**: Use Docker or cloud platform
5. **Integrate**: Connect Spotify for real music

---

## 🆘 Help & Support

**Installation Issues?**
→ See SETUP.md

**API Questions?**
→ See API_DOCUMENTATION.md

**System Design?**
→ See ARCHITECTURE.md

**Want to Help?**
→ See CONTRIBUTING.md

---

## 📈 Performance Tips

### Faster Recommendations
- Reduce song database size
- Limit recommendations returned
- Use lighter ML models

### Lower Memory Usage
- Store models separately
- Implement model quantization
- Use Redis for caching

### Better Accuracy
- Use larger BERT model
- Train custom emotion detector
- Expand song database with metadata

---

## 🎵 Music Selection Tips

**Happy Mood**: Up-tempo, Major keys, High energy
**Sad Mood**: Slow, Minor keys, Low energy  
**Angry Mood**: Aggressive, Powerful, High energy
**Calm Mood**: Relaxing, Ambient, Low energy

Songs tagged with mood + energy ensures better matches!

---

*For complete information, see the full documentation files.*
