"""
Backend package initialization
"""

import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from emotion_detector import (
    FacialEmotionDetector,
    TextSentimentAnalyzer,
    MultimodalEmotionDetector
)

from music_recommender import (
    MusicDatabase,
    RecommendationEngine,
    PlaylistGenerator
)

__all__ = [
    'FacialEmotionDetector',
    'TextSentimentAnalyzer',
    'MultimodalEmotionDetector',
    'MusicDatabase',
    'RecommendationEngine',
    'PlaylistGenerator'
]

__version__ = '1.0.0'
