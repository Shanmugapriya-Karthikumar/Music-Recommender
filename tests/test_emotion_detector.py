"""
Unit tests for emotion detector
"""

import unittest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'backend'))

from emotion_detector import FacialEmotionDetector, TextSentimentAnalyzer, MultimodalEmotionDetector


class TestTextSentimentAnalyzer(unittest.TestCase):
    """Test text sentiment analysis"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures"""
        cls.analyzer = TextSentimentAnalyzer()
    
    def test_happy_text(self):
        """Test happy emotion detection"""
        result = self.analyzer.analyze_emotion("I'm feeling great and happy!")
        self.assertIn('emotion', result)
        self.assertIn('confidence', result)
        self.assertGreater(result['confidence'], 0.0)
    
    def test_sad_text(self):
        """Test sad emotion detection"""
        result = self.analyzer.analyze_emotion("I'm feeling sad and down.")
        self.assertIn('emotion', result)
        self.assertGreater(result['confidence'], 0.0)
    
    def test_empty_text(self):
        """Test empty text handling"""
        result = self.analyzer.analyze_emotion("")
        self.assertIn('error', result)
    
    def test_neutral_text(self):
        """Test neutral text"""
        result = self.analyzer.analyze_emotion("The sky is blue.")
        self.assertIn('emotion', result)


class TestFacialEmotionDetector(unittest.TestCase):
    """Test facial emotion detection"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures"""
        cls.detector = FacialEmotionDetector()
    
    def test_detector_initialization(self):
        """Test that detector initializes"""
        self.assertIsNotNone(self.detector.emotion_labels)
        self.assertEqual(len(self.detector.emotion_labels), 7)


class TestMultimodalEmotionDetector(unittest.TestCase):
    """Test multimodal emotion detection"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures"""
        cls.detector = MultimodalEmotionDetector()
    
    def test_text_only_detection(self):
        """Test emotion detection from text only"""
        result = self.detector.detect_emotion(text_data="I'm very happy!")
        self.assertIn('combined_emotion', result)
        self.assertIn('confidence', result)
        self.assertIn('moods', result)
    
    def test_emotion_mood_mapping(self):
        """Test emotion to mood mapping"""
        moods = self.detector.emotion_to_mood.get('happy')
        self.assertIsNotNone(moods)
        self.assertIn('upbeat', moods)


if __name__ == '__main__':
    unittest.main()
