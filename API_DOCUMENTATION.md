# API Documentation

## Base URL
```
http://localhost:5000
```

## Authentication
Currently, no authentication is required. All endpoints are public.

---

## Health Check

### `GET /health`
Check if the API is running.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00",
  "version": "1.0.0"
}
```

---

## Emotion Detection

### `POST /api/detect/text`
Detect emotion from text input.

**Request:**
```json
{
  "text": "I'm feeling great today!",
  "user_id": "user123"
}
```

**Response:**
```json
{
  "success": true,
  "emotion_detection": {
    "emotion": "happy",
    "confidence": 0.85,
    "raw_sentiment": "POSITIVE",
    "message": "Text sentiment: POSITIVE (85% confidence)"
  },
  "user_id": "user123",
  "timestamp": "2024-01-01T12:00:00"
}
```

**Status Codes:**
- `200 OK` - Emotion detected successfully
- `400 Bad Request` - No text provided
- `500 Internal Server Error` - Processing error

---

### `POST /api/detect/image`
Detect emotion from facial expression in an image.

**Request (Base64 Image):**
```json
{
  "image": "base64_encoded_image_string",
  "user_id": "user123"
}
```

**Request (File Upload):**
```
Content-Type: multipart/form-data
file: [image_file]
user_id: "user123"
```

**Response:**
```json
{
  "success": true,
  "emotion_detection": {
    "emotion": "happy",
    "confidence": 0.78,
    "faces_detected": 1,
    "message": "Detected happy emotion with 78% confidence"
  },
  "user_id": "user123",
  "timestamp": "2024-01-01T12:00:00"
}
```

---

### `POST /api/detect/multimodal`
Detect emotion from both image and text.

**Request:**
```json
{
  "image": "base64_encoded_image",
  "text": "I'm feeling wonderful!",
  "user_id": "user123"
}
```

**Response:**
```json
{
  "success": true,
  "emotion_detection": {
    "facial_emotion": {
      "emotion": "happy",
      "confidence": 0.78
    },
    "text_emotion": {
      "emotion": "happy",
      "confidence": 0.92
    },
    "combined_emotion": "happy",
    "confidence": 0.85,
    "moods": ["upbeat", "energetic", "cheerful", "positive"]
  },
  "user_id": "user123",
  "timestamp": "2024-01-01T12:00:00"
}
```

---

## Music Recommendations

### `POST /api/recommendations`
Get music recommendations based on emotion.

**Request:**
```json
{
  "emotion": "happy",
  "num_recommendations": 5,
  "user_id": "user123"
}
```

**Response:**
```json
{
  "success": true,
  "emotion": "happy",
  "recommendations": [
    {
      "id": 1,
      "title": "Walking on Sunshine",
      "artist": "Katrina & The Waves",
      "mood": ["happy", "energetic"],
      "energy": 0.9,
      "valence": 0.95,
      "recommendation_score": 95.5
    },
    ...
  ],
  "count": 5,
  "user_id": "user123",
  "timestamp": "2024-01-01T12:00:00"
}
```

**Parameters:**
- `emotion` (required): One of [happy, sad, angry, fear, surprise, disgust, neutral]
- `num_recommendations` (optional): 1-20, default: 5
- `user_id` (optional): For personalization

---

## Playlists

### `POST /api/playlist`
Create an emotion-based or discovery playlist.

**Request - Emotion Playlist:**
```json
{
  "emotion": "happy",
  "duration_minutes": 30,
  "playlist_name": "Happy Vibes",
  "type": "emotion",
  "user_id": "user123"
}
```

**Request - Discovery Playlist:**
```json
{
  "emotion": "happy",
  "duration_minutes": 30,
  "type": "discovery",
  "exploration_level": 0.5,
  "user_id": "user123"
}
```

**Response:**
```json
{
  "success": true,
  "playlist": {
    "name": "Happy Vibes",
    "emotion": "happy",
    "created_at": "2024-01-01T12:00:00",
    "songs": [
      {
        "id": 1,
        "title": "Walking on Sunshine",
        "artist": "Katrina & The Waves",
        "mood": ["happy", "energetic"],
        "energy": 0.9,
        "valence": 0.95
      },
      ...
    ],
    "total_duration_seconds": 1800,
    "total_duration_minutes": 30,
    "total_songs": 10
  },
  "user_id": "user123",
  "timestamp": "2024-01-01T12:00:00"
}
```

**Parameters:**
- `emotion` (required): Target emotion
- `duration_minutes` (optional): Default 30
- `playlist_name` (optional): Custom name
- `type` (optional): "emotion" or "discovery"
- `exploration_level` (optional): For discovery mode, 0.0-1.0

---

## Songs

### `GET /api/songs`
Get all available songs in the database.

**Response:**
```json
{
  "success": true,
  "songs": [
    {
      "id": 1,
      "title": "Walking on Sunshine",
      "artist": "Katrina & The Waves",
      "mood": ["happy", "energetic"],
      "energy": 0.9,
      "valence": 0.95
    },
    ...
  ],
  "count": 25
}
```

---

## User Feedback

### `POST /api/feedback`
Submit feedback on a recommended song.

**Request:**
```json
{
  "user_id": "user123",
  "song_id": 1,
  "rating": 4.5,
  "feedback": "Great song!"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Feedback recorded",
  "user_id": "user123",
  "timestamp": "2024-01-01T12:00:00"
}
```

**Parameters:**
- `user_id` (optional): Default "anonymous"
- `song_id` (required): ID of the song
- `rating` (optional): 1.0-5.0
- `feedback` (optional): Text feedback

---

## User Sessions

### `GET /api/session/{user_id}`
Get user session information.

**Response:**
```json
{
  "success": true,
  "user_id": "user123",
  "session": {
    "created_at": "2024-01-01T12:00:00",
    "emotion_history": [
      {
        "emotion": "happy",
        "confidence": 0.85,
        "timestamp": "2024-01-01T12:00:00",
        "source": "text"
      },
      ...
    ],
    "recommendations": {
      "emotion": "happy",
      "songs": [...],
      "timestamp": "2024-01-01T12:00:00"
    },
    "feedback": [
      {
        "song_id": 1,
        "rating": 4.5,
        "feedback": "Great!",
        "timestamp": "2024-01-01T12:00:00"
      },
      ...
    ]
  },
  "emotion_history_count": 5
}
```

---

## Supported Emotions

### `GET /api/emotions`
Get list of supported emotions.

**Response:**
```json
{
  "emotions": [
    "happy",
    "sad",
    "angry",
    "fear",
    "surprise",
    "disgust",
    "neutral"
  ],
  "count": 7
}
```

---

## Error Handling

All errors follow this format:

```json
{
  "success": false,
  "error": "Error description",
  "timestamp": "2024-01-01T12:00:00"
}
```

**Common Status Codes:**
- `200 OK` - Successful request
- `400 Bad Request` - Invalid parameters
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

---

## Rate Limiting

Currently, no rate limiting is implemented. Production deployment should include rate limiting.

---

## CORS

CORS is enabled for all origins to support the Streamlit frontend.

---

## Examples

### Example 1: Text-based Emotion Detection + Recommendations

```bash
# Detect emotion from text
curl -X POST http://localhost:5000/api/detect/text \
  -H "Content-Type: application/json" \
  -d '{"text": "I am feeling amazing!", "user_id": "user1"}'

# Get recommendations (from the result emotion)
curl -X POST http://localhost:5000/api/recommendations \
  -H "Content-Type: application/json" \
  -d '{"emotion": "happy", "num_recommendations": 5, "user_id": "user1"}'
```

### Example 2: Create Playlist

```bash
curl -X POST http://localhost:5000/api/playlist \
  -H "Content-Type: application/json" \
  -d '{
    "emotion": "happy",
    "duration_minutes": 30,
    "playlist_name": "Workout Mix",
    "type": "emotion",
    "user_id": "user1"
  }'
```

### Example 3: Submit Feedback

```bash
curl -X POST http://localhost:5000/api/feedback \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user1",
    "song_id": 1,
    "rating": 4.5,
    "feedback": "Perfect for my mood!"
  }'
```

---

## WebSocket Support (Future)

Real-time updates will be supported via WebSocket in a future release.

---

## Version History

- **v1.0.0** (Current)
  - Text emotion detection
  - Image/facial emotion detection
  - Music recommendations
  - Playlist generation
  - User feedback system

---

For more information, see the main [README.md](../README.md)
