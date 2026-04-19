# Contributing to Emotion-Based Music Recommender

We welcome contributions! Here's how to get started.

## Development Setup

1. **Fork and Clone**
   ```bash
   git clone https://github.com/yourusername/emotion-music-recommender.git
   cd emotion-music-recommender
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r backend/requirements.txt
   pip install -r frontend/requirements.txt
   ```

## Making Changes

### Before You Start
- Check existing issues and PRs to avoid duplicates
- Create a new branch for your feature: `git checkout -b feature/your-feature-name`
- Keep commits focused and descriptive

### Code Style
- Follow PEP 8 guidelines
- Add type hints to functions
- Write docstrings for classes and complex functions
- Keep functions small and focused

### Adding New Features

#### New Emotion Detection Method
1. Add method to `FacialEmotionDetector` or `TextSentimentAnalyzer`
2. Update `MultimodalEmotionDetector` if needed
3. Add tests in `tests/test_emotion_detector.py`
4. Update documentation

#### New Recommendation Feature
1. Add method to `RecommendationEngine`
2. Update scoring algorithm if modifying recommendations
3. Add tests in `tests/test_music_recommender.py`
4. Update API endpoint if needed

#### New API Endpoint
1. Add route in `backend/api.py`
2. Follow existing patterns (request validation, response format)
3. Test with curl or Postman
4. Document in `API_DOCUMENTATION.md`

#### New UI Feature
1. Add to `frontend/app.py`
2. Use Streamlit components
3. Test locally with `streamlit run frontend/app.py`
4. Ensure API compatibility

### Testing
```bash
# Run tests
pytest tests/ -v

# Test specific module
pytest tests/test_emotion_detector.py -v

# Test with coverage
pytest --cov=backend tests/
```

### Documentation
- Update `README.md` for user-facing changes
- Update `API_DOCUMENTATION.md` for API changes
- Update `ARCHITECTURE.md` for architectural changes
- Add code comments for complex logic

## Commit Guidelines

```bash
# Good commit messages
git commit -m "Add facial emotion detection from webcam"
git commit -m "Fix recommendation scoring bias"
git commit -m "Improve text sentiment analysis accuracy"

# Not recommended
git commit -m "fix stuff"
git commit -m "updates"
```

## Pull Request Process

1. **Before Submitting**
   - Run tests and fix any failures
   - Check code style with pylint or flake8
   - Update documentation
   - Test locally with both backend and frontend

2. **Submit PR**
   - Use descriptive title: "Add [feature] to [component]"
   - Reference related issues: "Closes #123"
   - Describe changes in detail
   - Explain why this is needed

3. **Address Feedback**
   - Respond to all comments
   - Make requested changes
   - Re-test if needed
   - Force push updated code

## Reporting Bugs

1. **Search existing issues** to avoid duplicates
2. **Use the bug template** (if available)
3. **Include details**:
   - Python version
   - OS and environment
   - Steps to reproduce
   - Expected vs actual behavior
   - Error message and traceback
   - Relevant code or screenshots

Example issue title: "Emotion detection fails for PNG images"

## Feature Requests

1. **Check existing requests** to avoid duplicates
2. **Be specific** about what you want and why
3. **Provide examples** of the feature in use
4. **Consider alternatives** you've explored

Example: "Add support for batch emotion detection with multiple images"

## Development Tips

### Debugging Emotion Detector
```python
from backend.emotion_detector import MultimodalEmotionDetector

detector = MultimodalEmotionDetector()
result = detector.detect_emotion(text_data="I'm happy!")
print(result)
```

### Debugging Recommendations
```python
from backend.music_recommender import RecommendationEngine

engine = RecommendationEngine()
recs = engine.get_personalized_recommendations('happy', num_recommendations=5)
for rec in recs:
    print(f"{rec['title']} - Score: {rec['recommendation_score']}")
```

### Testing API Locally
```bash
# Use curl
curl -X POST http://localhost:5000/api/detect/text \
  -H "Content-Type: application/json" \
  -d '{"text": "I feel amazing!"}'

# Or use Python requests
import requests
response = requests.post('http://localhost:5000/api/detect/text',
                        json={'text': 'I feel amazing!'})
print(response.json())
```

## Code Review Checklist

When reviewing PRs:
- [ ] Code follows style guidelines
- [ ] No unnecessary duplication
- [ ] Comments and docstrings present
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] No breaking changes (or discussed)
- [ ] Performance impact considered

## Areas Needing Help

- [ ] Improve facial emotion detection model
- [ ] Expand song database
- [ ] Add more music sources (Spotify, Apple Music)
- [ ] Implement user authentication
- [ ] Add advanced analytics
- [ ] Mobile app support
- [ ] Performance optimization
- [ ] Documentation improvements

## Code of Conduct

- Be respectful to all contributors
- Welcome diverse perspectives
- Focus on the code, not the person
- Help others learn and grow
- Support a harassment-free environment

## Questions?

- Open a discussion issue
- Check existing issues and documentation
- Ask for help in PR comments
- Be patient while awaiting responses

---

**Thank you for contributing!** 🎵
