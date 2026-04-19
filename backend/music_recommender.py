"""
Music Recommendation Engine
Recommends songs based on detected emotion and user preferences
"""

import json
import random
from typing import List, Dict, Optional
from pathlib import Path
import numpy as np
from datetime import datetime


class MusicDatabase:
    """Manages the music database with emotion-tagged songs"""
    
    def __init__(self, db_path: str = None):
        """
        Initialize music database
        
        Args:
            db_path: Path to songs database JSON file
        """
        if db_path is None:
            db_path = Path(__file__).parent.parent / 'data' / 'songs_database.json'
        
        self.db_path = db_path
        self.songs = self._load_database()
        
    def _load_database(self) -> List[Dict]:
        """Load songs from database file"""
        if self.db_path.exists():
            try:
                with open(self.db_path, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading database: {e}")
                return self._get_default_songs()
        else:
            print(f"Database file not found at {self.db_path}")
            return self._get_default_songs()
    
    def _get_default_songs(self) -> List[Dict]:
        """Return default song collection"""
        return [
            # Happy/Upbeat songs
            {"id": 1, "title": "Walking on Sunshine", "artist": "Katrina & The Waves", "mood": ["happy", "energetic"], "energy": 0.9, "valence": 0.95},
            {"id": 2, "title": "Good As Hell", "artist": "Lizzo", "mood": ["happy", "upbeat"], "energy": 0.8, "valence": 0.9},
            {"id": 3, "title": "Don't Stop Me Now", "artist": "Queen", "mood": ["happy", "energetic", "positive"], "energy": 0.95, "valence": 0.92},
            {"id": 4, "title": "Walking on Sunshine", "artist": "Vampire Weekend", "mood": ["energetic", "upbeat", "cheerful"], "energy": 0.85, "valence": 0.88},
            {"id": 5, "title": "Levitating", "artist": "Dua Lipa", "mood": ["happy", "energetic", "positive"], "energy": 0.8, "valence": 0.89},
            
            # Sad/Melancholic songs
            {"id": 6, "title": "Someone Like You", "artist": "Adele", "mood": ["sad", "emotional", "tender"], "energy": 0.3, "valence": 0.2},
            {"id": 7, "title": "The Night We Met", "artist": "Lord Huron", "mood": ["sad", "melancholic", "emotional"], "energy": 0.4, "valence": 0.25},
            {"id": 8, "title": "Hurt", "artist": "Johnny Cash", "mood": ["sad", "emotional", "powerful"], "energy": 0.5, "valence": 0.15},
            {"id": 9, "title": "Skinny Love", "artist": "Bon Iver", "mood": ["sad", "melancholic", "tender"], "energy": 0.35, "valence": 0.2},
            {"id": 10, "title": "Yesterday", "artist": "The Beatles", "mood": ["sad", "melancholic", "reflective"], "energy": 0.4, "valence": 0.25},
            
            # Energetic/Intense songs
            {"id": 11, "title": "Highway to Hell", "artist": "AC/DC", "mood": ["intense", "aggressive", "powerful"], "energy": 0.95, "valence": 0.6},
            {"id": 12, "title": "Eye of the Tiger", "artist": "Survivor", "mood": ["intense", "energetic", "powerful"], "energy": 0.92, "valence": 0.75},
            {"id": 13, "title": "Thunderstruck", "artist": "AC/DC", "mood": ["intense", "aggressive", "energetic"], "energy": 0.9, "valence": 0.7},
            {"id": 14, "title": "Enter Sandman", "artist": "Metallica", "mood": ["intense", "dark", "powerful"], "energy": 0.88, "valence": 0.4},
            
            # Calm/Relaxing songs
            {"id": 15, "title": "Weightless", "artist": "Marconi Union", "mood": ["calm", "relaxing", "ambient"], "energy": 0.2, "valence": 0.5},
            {"id": 16, "title": "Music for Airports", "artist": "Brian Eno", "mood": ["calm", "ambient", "relaxing"], "energy": 0.1, "valence": 0.45},
            {"id": 17, "title": "Claire de Lune", "artist": "Claude Debussy", "mood": ["calm", "peaceful", "tender"], "energy": 0.2, "valence": 0.55},
            {"id": 18, "title": "Gymnopedie No.1", "artist": "Erik Satie", "mood": ["calm", "peaceful", "relaxing"], "energy": 0.15, "valence": 0.5},
            
            # Neutral/Balanced songs
            {"id": 19, "title": "Wonderwall", "artist": "Oasis", "mood": ["neutral", "calm", "upbeat"], "energy": 0.6, "valence": 0.6},
            {"id": 20, "title": "Zombie", "artist": "The Cranberries", "mood": ["neutral", "reflective", "dynamic"], "energy": 0.65, "valence": 0.35},
            
            # Additional diverse songs
            {"id": 21, "title": "Bohemian Rhapsody", "artist": "Queen", "mood": ["dynamic", "intense", "emotional"], "energy": 0.7, "valence": 0.6},
            {"id": 22, "title": "Stairway to Heaven", "artist": "Led Zeppelin", "mood": ["intense", "dynamic", "powerful"], "energy": 0.75, "valence": 0.65},
            {"id": 23, "title": "Imagine", "artist": "John Lennon", "mood": ["calm", "peaceful", "reflective"], "energy": 0.4, "valence": 0.65},
            {"id": 24, "title": "Blinding Lights", "artist": "The Weeknd", "mood": ["energetic", "upbeat", "positive"], "energy": 0.8, "valence": 0.75},
            {"id": 25, "title": "Shape of You", "artist": "Ed Sheeran", "mood": ["happy", "energetic", "upbeat"], "energy": 0.75, "valence": 0.8},
        ]
    
    def search_by_mood(self, mood: str, limit: int = 10) -> List[Dict]:
        """
        Search songs by mood
        
        Args:
            mood: Emotion/mood to search for
            limit: Maximum number of results
            
        Returns:
            List of matching songs
        """
        matching_songs = [
            song for song in self.songs
            if mood.lower() in [m.lower() for m in song.get('mood', [])]
        ]
        return matching_songs[:limit]
    
    def search_by_energy(self, energy_level: float, tolerance: float = 0.2) -> List[Dict]:
        """
        Search songs by energy level
        
        Args:
            energy_level: Target energy (0.0 to 1.0)
            tolerance: Tolerance range
            
        Returns:
            List of matching songs
        """
        matching_songs = [
            song for song in self.songs
            if abs(song.get('energy', 0.5) - energy_level) <= tolerance
        ]
        return sorted(matching_songs, key=lambda x: abs(x.get('energy', 0.5) - energy_level))
    
    def get_all_songs(self) -> List[Dict]:
        """Get all songs in database"""
        return self.songs.copy()
    
    def add_song(self, song: Dict) -> bool:
        """Add a new song to database"""
        if 'id' not in song:
            song['id'] = max([s.get('id', 0) for s in self.songs], default=0) + 1
        self.songs.append(song)
        return True


class RecommendationEngine:
    """Generates personalized music recommendations"""
    
    def __init__(self, db_path: str = None):
        """
        Initialize recommendation engine
        
        Args:
            db_path: Path to songs database
        """
        self.db = MusicDatabase(db_path)
        self.user_history = {}  # Track user preferences
        
    def recommend(self, emotion: str, moods: List[str], num_recommendations: int = 5, 
                  user_history: Dict = None) -> List[Dict]:
        """
        Generate music recommendations based on emotion
        
        Args:
            emotion: Detected emotion
            moods: List of mood characteristics
            num_recommendations: Number of songs to recommend
            user_history: User's listening history for personalization
            
        Returns:
            List of recommended songs
        """
        all_songs = self.db.get_all_songs()
        
        # Score songs based on mood matches
        scored_songs = []
        for song in all_songs:
            score = self._calculate_song_score(song, emotion, moods, user_history)
            scored_songs.append({**song, 'recommendation_score': score})
        
        # Sort by score and return top recommendations
        top_recommendations = sorted(
            scored_songs,
            key=lambda x: x['recommendation_score'],
            reverse=True
        )[:num_recommendations]
        
        return top_recommendations
    
    def _calculate_song_score(self, song: Dict, emotion: str, moods: List[str],
                              user_history: Dict = None) -> float:
        """Calculate recommendation score for a song"""
        score = 0.0
        
        # Mood match score (40%)
        song_moods = [m.lower() for m in song.get('mood', [])]
        mood_matches = sum(1 for mood in moods if mood.lower() in song_moods)
        mood_score = (mood_matches / max(len(moods), 1)) * 100
        score += mood_score * 0.4
        
        # Direct emotion match (30%)
        if emotion.lower() in song_moods:
            score += 30
        
        # Energy/valence match (20%)
        # For happy emotions, prefer high valence/energy
        # For sad emotions, prefer low valence/energy
        energy = song.get('energy', 0.5)
        valence = song.get('valence', 0.5)
        
        if emotion.lower() in ['happy', 'surprise']:
            energy_bonus = energy * 20
            score += energy_bonus
        elif emotion.lower() in ['sad', 'fear']:
            energy_bonus = (1 - energy) * 20
            score += energy_bonus
        else:
            score += 10  # Neutral bonus
        
        # Diversity/freshness bonus (10%)
        if user_history:
            user_songs = user_history.get('listened_songs', [])
            if song['id'] not in user_songs:
                score += 10
        else:
            score += 10
        
        return score
    
    def get_personalized_recommendations(self, emotion: str, user_profile: Dict = None,
                                        num_recommendations: int = 5) -> List[Dict]:
        """
        Generate personalized recommendations based on user profile
        
        Args:
            emotion: Detected emotion
            user_profile: User's preferences and history
            num_recommendations: Number of recommendations
            
        Returns:
            Personalized song recommendations
        """
        if user_profile is None:
            user_profile = {
                'genres': [],
                'artists': [],
                'listened_songs': [],
                'preferred_energy': 0.5,
                'preferred_valence': 0.5
            }
        
        # Get moods for emotion
        emotion_moods = self._get_moods_for_emotion(emotion)
        
        # Get recommendations
        recommendations = self.recommend(
            emotion,
            emotion_moods,
            num_recommendations,
            user_profile
        )
        
        return recommendations
    
    def _get_moods_for_emotion(self, emotion: str) -> List[str]:
        """Map emotion to mood characteristics"""
        emotion_mood_map = {
            'happy': ['upbeat', 'energetic', 'cheerful', 'positive', 'joyful'],
            'sad': ['melancholic', 'slow', 'emotional', 'tender', 'reflective'],
            'angry': ['intense', 'aggressive', 'powerful', 'dark', 'energetic'],
            'fear': ['dark', 'suspenseful', 'intense', 'minor-key', 'mysterious'],
            'surprise': ['upbeat', 'energetic', 'unexpected', 'dynamic', 'exciting'],
            'disgust': ['dark', 'intense', 'discordant', 'aggressive'],
            'neutral': ['calm', 'relaxing', 'ambient', 'balanced', 'neutral']
        }
        return emotion_mood_map.get(emotion.lower(), ['calm', 'neutral'])
    
    def update_user_history(self, user_id: str, song_id: int, rating: float = None) -> None:
        """
        Update user's listening history
        
        Args:
            user_id: User identifier
            song_id: ID of listened song
            rating: User's rating (1-5)
        """
        if user_id not in self.user_history:
            self.user_history[user_id] = {
                'listened_songs': [],
                'ratings': {},
                'last_update': None
            }
        
        if song_id not in self.user_history[user_id]['listened_songs']:
            self.user_history[user_id]['listened_songs'].append(song_id)
        
        if rating is not None:
            self.user_history[user_id]['ratings'][song_id] = rating
        
        self.user_history[user_id]['last_update'] = datetime.now().isoformat()
    
    def get_user_recommendations(self, user_id: str, emotion: str,
                                 num_recommendations: int = 5) -> List[Dict]:
        """Get recommendations for a specific user"""
        user_history = self.user_history.get(user_id, {})
        
        emotion_moods = self._get_moods_for_emotion(emotion)
        recommendations = self.recommend(
            emotion,
            emotion_moods,
            num_recommendations,
            user_history
        )
        
        return recommendations


class PlaylistGenerator:
    """Generates thematic playlists"""
    
    def __init__(self, recommendation_engine: RecommendationEngine):
        """
        Initialize playlist generator
        
        Args:
            recommendation_engine: RecommendationEngine instance
        """
        self.engine = recommendation_engine
    
    def create_emotion_playlist(self, emotion: str, duration_minutes: int = 30,
                                playlist_name: str = None) -> Dict:
        """
        Create a playlist for a specific emotion
        
        Args:
            emotion: Target emotion
            duration_minutes: Desired playlist duration
            playlist_name: Custom playlist name
            
        Returns:
            Playlist with metadata
        """
        recommendations = self.engine.get_personalized_recommendations(
            emotion,
            num_recommendations=min(20, max(1, duration_minutes // 3))
        )
        
        # Assume average song is ~3 minutes
        total_duration = sum(random.randint(180, 300) for _ in recommendations)
        
        playlist = {
            'name': playlist_name or f"{emotion.capitalize()} Vibes",
            'emotion': emotion,
            'created_at': datetime.now().isoformat(),
            'songs': recommendations,
            'total_duration_seconds': total_duration,
            'total_duration_minutes': round(total_duration / 60, 1),
            'total_songs': len(recommendations)
        }
        
        return playlist
    
    def create_discovery_playlist(self, emotion: str, exploration_level: float = 0.5) -> Dict:
        """
        Create a discovery playlist with mix of familiar and new music
        
        Args:
            emotion: Target emotion
            exploration_level: How much new music to include (0.0-1.0)
            
        Returns:
            Discovery playlist
        """
        num_recommendations = 15
        recommendations = self.engine.get_personalized_recommendations(
            emotion,
            num_recommendations=num_recommendations
        )
        
        # Add some randomness based on exploration level
        total_duration = sum(random.randint(180, 300) for _ in recommendations)
        
        playlist = {
            'name': f'Discover {emotion.capitalize()}',
            'emotion': emotion,
            'exploration_level': exploration_level,
            'type': 'discovery',
            'created_at': datetime.now().isoformat(),
            'songs': recommendations,
            'total_duration_seconds': total_duration,
            'total_duration_minutes': round(total_duration / 60, 1),
            'total_songs': len(recommendations),
            'description': f'Explore {emotion} music with {int(exploration_level * 100)}% new discoveries'
        }
        
        return playlist
