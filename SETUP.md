# 🎵 Emotion-Based Music Recommender - Installation & Setup Guide

## System Requirements

- **OS**: Windows, macOS, or Linux
- **Python**: 3.8 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **GPU**: Optional (for faster processing)
- **Disk Space**: 2GB for dependencies and models

## Step-by-Step Installation

### 1. Clone or Download the Project

```bash
# Clone from GitHub
git clone https://github.com/yourusername/emotion-music-recommender.git
cd emotion-music-recommender

# Or extract the downloaded ZIP file
```

### 2. Set Up Python Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### 3. Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
cd ..
```

**Important Notes for Windows Users:**
- For OpenCV with GPU support, you might need Visual C++ redistributables
- If torch installation fails, try: `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu`

### 4. Install Frontend Dependencies

```bash
cd frontend
pip install -r requirements.txt
cd ..
```

### 5. Configure Environment Variables

```bash
# Copy example configuration
cp .env.example .env

# Edit .env file with your settings (optional)
# Default settings should work for local development
```

### 6. Verify Installation

```bash
# Test backend
python -c "import flask; print('Flask OK')"
python -c "import torch; print('PyTorch OK')"
python -c "import transformers; print('Transformers OK')"

# Test frontend
python -c "import streamlit; print('Streamlit OK')"
```

## Running the Application

### Option 1: Using Command Line (Recommended)

**Terminal 1 - Start Backend:**
```bash
cd backend
python api.py
```

You should see:
```
🎵 Emotion-Based Music Recommender API
==================================================
Starting Flask server...
Running on http://0.0.0.0:5000
```

**Terminal 2 - Start Frontend:**
```bash
cd frontend
streamlit run app.py
```

You should see:
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

Open your browser to http://localhost:8501

### Option 2: Using Python Scripts (If Available)

```bash
# Start all components
python run.py  # (if available in project root)
```

## First Time Setup Checklist

- [ ] Python 3.8+ installed and working
- [ ] Virtual environment created and activated
- [ ] All dependencies installed without errors
- [ ] `.env` file configured (can use defaults)
- [ ] Backend API starts successfully
- [ ] Frontend (Streamlit) launches without errors
- [ ] Can access http://localhost:8501 in browser

## Troubleshooting

### Issue: "ModuleNotFoundError" for dependencies

**Solution:**
```bash
# Ensure virtual environment is activated (you should see (venv) in prompt)
# Reinstall required packages
pip install --upgrade -r backend/requirements.txt
pip install --upgrade -r frontend/requirements.txt
```

### Issue: Port 5000 already in use

**Solution:**
```bash
# Option 1: Kill process using port 5000
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Option 2: Change port in backend/api.py
# Edit line: app.run(..., port=5001)
```

### Issue: Streamlit connection refused

**Solution:**
```bash
# Ensure backend is running first
# Check if backend is accessible
curl http://localhost:5000/health

# Frontend tries to connect to backend - wait 2-3 seconds after starting backend
```

### Issue: "CUDA" or GPU-related errors

**Solution:**
```bash
# Use CPU-only version (recommended for most users)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Restart the application
```

### Issue: Webcam not working

**Solution:**
- Check browser permissions (allow camera access)
- Verify no other app is using the camera
- Try a different browser
- Update webcam drivers

## Performance Tips

### Faster Performance
```bash
# Use GPU if available
# Edit backend/api.py, line with "device=-1" to "device=0"

# Reduce model sizes
# Edit emotion_detector.py sentiment model to use smaller version
```

### Lower Memory Usage
```bash
# Limit batch size
# Reduce number of recommendations returned
# Clear browser cache occasionally
```

## Using with Different Data

### Add Custom Songs

1. Edit `data/songs_database.json`
2. Add new song entries:
```json
{
  "id": 26,
  "title": "Your Song",
  "artist": "Your Artist",
  "mood": ["happy", "energetic"],
  "energy": 0.8,
  "valence": 0.9
}
```

### Modify Emotion Categories

Edit `data/emotion_mappings.json` to add custom emotion mappings.

## Running Tests

```bash
# From project root
pip install pytest

# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_emotion_detector.py -v
```

## Next Steps

1. **Explore the UI**: Try text analysis, image upload, and recommendations
2. **Rate Songs**: Provide feedback to improve recommendations
3. **Create Playlists**: Generate themed playlists
4. **Check Analytics**: View mood patterns and statistics

## Need Help?

1. Check the main `README.md` for feature explanations
2. Review code comments in backend modules
3. Check terminal output for error messages
4. Verify all dependencies are properly installed

## Advanced Setup

### Using Docker (Optional)

```bash
# Build Docker images
docker-compose build

# Start all services
docker-compose up

# Access at http://localhost:8501
```

### Production Deployment

See `DEPLOYMENT.md` for production setup instructions.

---

**Happy Emotion-Based Music Recommending!** 🎵😊
