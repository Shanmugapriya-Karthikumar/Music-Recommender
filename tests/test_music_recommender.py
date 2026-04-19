"""
Unit tests for music recommender
"""

import unittest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'backend'))

from music_recommender import MusicDatabase, RecommendationEngine, PlaylistGenerator


class TestMusicDatabase(unittest.TestCase):
    """Test music database operations"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.db = MusicDatabase()
    
    def test_database_loading(self):
        """Test that database loads"""
        songs = self.db.get_all_songs()
        self.assertGreater(len(songs), 0)
    
    def test_search_by_mood(self):
        """Test mood-based search"""
        happy_songs = self.db.search_by_mood('happy', limit=10)
        self.assertGreater(len(happy_songs), 0)
        
        for song in happy_songs:
            self.assertIn('happy', [m.lower() for m in song.get('mood', [])])
    
    def test_search_by_energy(self):
        """Test energy-based search"""
        high_energy = self.db.search_by_energy(0.8, tolerance=0.2)
        self.assertGreater(len(high_energy), 0)
    
    def test_add_song(self):
        """Test adding a song"""
        initial_count = len(self.db.get_all_songs())
        
        new_song = {
            "title": "Test Song",
            "artist": "Test Artist",
            "mood": ["test"],
            "energy": 0.5,
            "valence": 0.5
        }
        
        self.db.add_song(new_song)
        self.assertEqual(len(self.db.get_all_songs()), initial_count + 1)


class TestRecommendationEngine(unittest.TestCase):
    """Test recommendation engine"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.engine = RecommendationEngine()
    
    def test_basic_recommendation(self):
        """Test basic recommendation"""
        recs = self.engine.recommend('happy', ['upbeat', 'energetic'], num_recommendations=5)
        self.assertEqual(len(recs), 5)
        
        for rec in recs:
            self.assertIn('recommendation_score', rec)
    
    def test_personalized_recommendations(self):
        """Test personalized recommendations"""
        user_profile = {
            'genres': ['pop', 'rock'],
            'artists': ['Queen', 'Adele'],
            'listened_songs': [1, 2],
            'preferred_energy': 0.7,
            'preferred_valence': 0.6
        }
        
        recs = self.engine.get_personalized_recommendations(
            'happy',
            user_profile=user_profile,
            num_recommendations=5
        )
        
        self.assertEqual(len(recs), 5)
    
    def test_user_history_update(self):
        """Test updating user history"""
        user_id = "test_user"
        song_id = 1
        rating = 4.5
        
        self.engine.update_user_history(user_id, song_id, rating)
        
        self.assertIn(user_id, self.engine.user_history)
        self.assertIn(song_id, self.engine.user_history[user_id]['listened_songs'])
        self.assertEqual(self.engine.user_history[user_id]['ratings'][song_id], rating)
    
    def test_emotion_to_mood_mapping(self):
        """Test emotion to mood mapping"""
        emotions = ['happy', 'sad', 'angry', 'fear', 'surprise', 'disgust', 'neutral']
        
        for emotion in emotions:
            moods = self.engine._get_moods_for_emotion(emotion)
            self.assertGreater(len(moods), 0)


class TestPlaylistGenerator(unittest.TestCase):
    """Test playlist generation"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.engine = RecommendationEngine()
        self.generator = PlaylistGenerator(self.engine)
    
    def test_create_emotion_playlist(self):
        """Test emotion playlist creation"""
        playlist = self.generator.create_emotion_playlist(
            'happy',
            duration_minutes=30,
            playlist_name="Happy Vibes"
        )
        
        self.assertEqual(playlist['emotion'], 'happy')
        self.assertEqual(playlist['name'], 'Happy Vibes')
        self.assertGreater(len(playlist['songs']), 0)
        self.assertIn('total_duration_minutes', playlist)
    
    def test_create_discovery_playlist(self):
        """Test discovery playlist creation"""
        playlist = self.generator.create_discovery_playlist(
            'happy',
            exploration_level=0.5
        )
        
        self.assertEqual(playlist['emotion'], 'happy')
        self.assertEqual(playlist['type'], 'discovery')
        self.assertEqual(playlist['exploration_level'], 0.5)
        self.assertGreater(len(playlist['songs']), 0)


if __name__ == '__main__':
    unittest.main()
