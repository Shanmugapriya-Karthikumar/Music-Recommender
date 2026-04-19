"""
Streamlit Frontend for Emotion-Based Music Recommender
Interactive UI for emotion detection and music recommendations
"""

import streamlit as st
import requests
import json
from PIL import Image
from datetime import datetime
import base64
import io
import pandas as pd
from pathlib import Path


# Set page config
st.set_page_config(
    page_title="🎵 Emotion Music Recommender",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3em;
        font-weight: bold;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 10px;
    }
    
    .emotion-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 10px 0;
    }
    
    .song-card {
        background: #f0f2f6;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        border-left: 4px solid #667eea;
    }
    
    .metric-box {
        background: #e8f4f8;
        padding: 15px;
        border-radius: 8px;
        text-align: center;
        margin: 10px;
    }
</style>
""", unsafe_allow_html=True)

# API Configuration
API_BASE_URL = "http://localhost:5000"
BACKEND_AVAILABLE = False

# Check if backend is available
def check_backend():
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=2)
        return response.status_code == 200
    except:
        return False


def image_to_base64(image):
    """Convert PIL Image to base64 string"""
    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    return img_str


def detect_emotion_from_text(text, user_id="default"):
    """Call backend API to detect emotion from text"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/detect/text",
            json={"text": text, "user_id": user_id},
            timeout=10
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"API Error: {response.status_code}"}
    except Exception as e:
        return {"error": f"Connection Error: {str(e)}"}


def detect_emotion_from_image(image, user_id="default"):
    """Call backend API to detect emotion from image"""
    try:
        image_base64 = image_to_base64(image)
        response = requests.post(
            f"{API_BASE_URL}/api/detect/image",
            json={"image": image_base64, "user_id": user_id},
            timeout=10
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"API Error: {response.status_code}"}
    except Exception as e:
        return {"error": f"Connection Error: {str(e)}"}


def get_recommendations(emotion, num_recommendations=5, user_id="default"):
    """Get music recommendations for detected emotion"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/recommendations",
            json={
                "emotion": emotion,
                "num_recommendations": num_recommendations,
                "user_id": user_id
            },
            timeout=10
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"API Error: {response.status_code}"}
    except Exception as e:
        return {"error": f"Connection Error: {str(e)}"}


def create_playlist(emotion, duration_minutes=30, playlist_type="emotion", user_id="default"):
    """Create a themed playlist"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/playlist",
            json={
                "emotion": emotion,
                "duration_minutes": duration_minutes,
                "type": playlist_type,
                "user_id": user_id
            },
            timeout=10
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"API Error: {response.status_code}"}
    except Exception as e:
        return {"error": f"Connection Error: {str(e)}"}


def submit_feedback(song_id, rating, feedback="", user_id="default"):
    """Submit feedback on a song"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/feedback",
            json={
                "song_id": song_id,
                "rating": rating,
                "feedback": feedback,
                "user_id": user_id
            },
            timeout=10
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"API Error: {response.status_code}"}
    except Exception as e:
        return {"error": f"Connection Error: {str(e)}"}


# Main App
def main():
    # Header
    st.markdown('<div class="main-header">🎵 Emotion-Based Music Recommender</div>', unsafe_allow_html=True)
    st.markdown("---")

    # Sidebar
    with st.sidebar:
        st.title("⚙️ Controls")
        
        # Check backend status
        if check_backend():
            st.success("✅ Backend Connected")
            BACKEND_AVAILABLE = True
        else:
            st.warning("⚠️ Backend Not Available")
            st.info("Make sure the Flask backend is running. Start it with: `python backend/api.py`")
            BACKEND_AVAILABLE = False

        # User ID
        user_id = st.text_input("User ID (optional)", "default_user")

        # Navigation
        st.markdown("---")
        st.subheader("📍 Navigation")
        page = st.radio(
            "Select a page:",
            ["🏠 Home", "😊 Emotion Detection", "🎶 Get Recommendations", "📋 Create Playlist", "📊 Dashboard"]
        )

    # Page routing
    if page == "🏠 Home":
        show_home_page()
    elif page == "😊 Emotion Detection":
        show_emotion_detection_page(user_id)
    elif page == "🎶 Get Recommendations":
        show_recommendations_page(user_id)
    elif page == "📋 Create Playlist":
        show_playlist_page(user_id)
    elif page == "📊 Dashboard":
        show_dashboard_page()


def show_home_page():
    """Home page"""
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("""
        ## Welcome to 🎵 Emotion-Based Music Recommender
        
        This application uses artificial intelligence to:
        
        1. **Detect Your Mood** - Through facial expressions or text input
        2. **Analyze Emotions** - Using advanced ML models
        3. **Recommend Songs** - Personalized music suggestions based on your mood
        4. **Create Playlists** - Curated playlists for your emotional state
        
        ### How It Works:
        
        - **Facial Recognition**: Upload an image or use your webcam to detect emotions from facial expressions
        - **Text Analysis**: Describe your feelings in text and get emotion analysis
        - **Music Matching**: AI matches your detected emotion with songs from our music database
        - **Personalization**: Your ratings and feedback improve future recommendations
        """)
    
    with col2:
        st.image("https://images.unsplash.com/photo-1470225620780-dba8ba36b745?w=400&h=400&fit=crop",
                caption="Music Mood Detection", use_column_width=True)
    
    # Features
    st.markdown("---")
    st.subheader("✨ Features")
    
    features = [
        ("😊 Emotion Detection", "Detect emotions from images, facial expressions, or text input"),
        ("🎵 Smart Recommendations", "Get personalized song suggestions based on your mood"),
        ("📋 Playlist Creation", "Generate themed playlists for any emotion"),
        ("📊 Mood Tracking", "Track your emotional patterns over time"),
        ("⭐ Feedback System", "Rate songs and improve recommendations"),
        ("🔄 Discovery Mode", "Explore new music while staying in your mood")
    ]
    
    cols = st.columns(3)
    for i, (title, desc) in enumerate(features):
        with cols[i % 3]:
            st.markdown(f"""
            <div class='metric-box'>
            <h4>{title}</h4>
            <p>{desc}</p>
            </div>
            """, unsafe_allow_html=True)


def show_emotion_detection_page(user_id):
    """Emotion detection page"""
    st.header("😊 Emotion Detection")
    
    detection_method = st.tabs(["📝 Text Analysis", "🖼️ Image Analysis", "🎬 Webcam"])
    
    # Text Analysis Tab
    with detection_method[0]:
        st.subheader("Analyze Emotion from Text")
        text_input = st.text_area(
            "How are you feeling? Describe your mood or thoughts...",
            height=150,
            placeholder="Example: I'm feeling great and excited about the weekend!"
        )
        
        if st.button("🔍 Analyze Text", key="analyze_text"):
            if text_input:
                with st.spinner("Analyzing emotion..."):
                    result = detect_emotion_from_text(text_input, user_id)
                    
                    if "error" not in result:
                        detection = result.get('emotion_detection', {})
                        emotion = detection.get('emotion', 'neutral').upper()
                        confidence = detection.get('confidence', 0)
                        
                        st.success("✅ Analysis Complete")
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Detected Emotion", emotion)
                        with col2:
                            st.metric("Confidence", f"{confidence:.1%}")
                        
                        st.info(detection.get('message', 'Analysis complete'))
                        
                        # Show recommendations immediately
                        if st.button("🎵 Get Recommendations for this Emotion"):
                            with st.spinner("Fetching recommendations..."):
                                rec_result = get_recommendations(emotion.lower(), user_id=user_id)
                                if "recommendations" in rec_result:
                                    show_recommendations(rec_result['recommendations'])
                    else:
                        st.error(f"Error: {result.get('error')}")
            else:
                st.warning("Please enter some text to analyze")
    
    # Image Analysis Tab
    with detection_method[1]:
        st.subheader("Analyze Emotion from Image")
        
        image_source = st.radio("Image Source:", ["Upload Image", "Use URL"])
        
        if image_source == "Upload Image":
            uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
            if uploaded_file is not None:
                image = Image.open(uploaded_file)
                st.image(image, caption="Uploaded Image", use_column_width=True)
                
                if st.button("🔍 Analyze Image", key="analyze_image"):
                    with st.spinner("Analyzing facial expression..."):
                        result = detect_emotion_from_image(image, user_id)
                        
                        if "error" not in result:
                            detection = result.get('emotion_detection', {})
                            emotion = detection.get('emotion', 'neutral').upper()
                            confidence = detection.get('confidence', 0)
                            
                            st.success("✅ Analysis Complete")
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                st.metric("Detected Emotion", emotion)
                            with col2:
                                st.metric("Confidence", f"{confidence:.1%}")
                            
                            st.info(detection.get('message', 'Analysis complete'))
                        else:
                            st.error(f"Error: {result.get('error')}")
        else:
            image_url = st.text_input("Enter image URL:")
            if image_url:
                try:
                    response = requests.get(image_url)
                    image = Image.open(io.BytesIO(response.content))
                    st.image(image, caption="Image from URL", use_column_width=True)
                except:
                    st.error("Could not load image from URL")
    
    # Webcam Tab
    with detection_method[2]:
        st.subheader("Analyze Emotion from Webcam")
        st.info("🎬 Webcam feature requires camera access. Click the button to start capture.")
        
        if st.button("📷 Start Webcam Capture"):
            st.warning("Note: Webcam feature requires local setup. Use the Text or Image analysis for now.")


def show_recommendations_page(user_id):
    """Recommendations page"""
    st.header("🎶 Get Music Recommendations")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        selected_emotion = st.selectbox(
            "Select an emotion:",
            ["happy", "sad", "angry", "fear", "surprise", "disgust", "neutral"]
        )
    
    with col2:
        num_recommendations = st.slider("Number of recommendations:", 1, 20, 5)
    
    if st.button("🎵 Get Recommendations"):
        with st.spinner("Fetching recommendations..."):
            result = get_recommendations(selected_emotion, num_recommendations, user_id)
            
            if "recommendations" in result:
                st.success(f"✅ Found {result['count']} recommendations for '{selected_emotion}' mood")
                show_recommendations(result['recommendations'])
            else:
                st.error(f"Error: {result.get('error')}")


def show_recommendations(songs):
    """Display recommendations"""
    st.markdown("---")
    st.subheader("📋 Recommended Songs")
    
    for idx, song in enumerate(songs, 1):
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f"""
            <div class='song-card'>
            <h4>{idx}. {song.get('title', 'Unknown')} - {song.get('artist', 'Unknown Artist')}</h4>
            <p><strong>Mood:</strong> {', '.join(song.get('mood', []))}</p>
            <p><strong>Score:</strong> {song.get('recommendation_score', 0):.2f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            rating = st.slider(
                "Rate this song",
                0.0, 5.0, 3.0, step=0.5,
                key=f"rating_{song.get('id')}",
                label_visibility="collapsed"
            )
            if st.button("✅ Like", key=f"like_{song.get('id')}"):
                result = submit_feedback(song.get('id'), rating, user_id=user_id)
                if "success" in result and result["success"]:
                    st.success("Feedback recorded!")


def show_playlist_page(user_id):
    """Create playlist page"""
    st.header("📋 Create Playlist")
    
    col1, col2 = st.columns(2)
    
    with col1:
        emotion = st.selectbox(
            "Select emotion for playlist:",
            ["happy", "sad", "angry", "calm", "neutral"],
            key="playlist_emotion"
        )
        
        duration = st.slider("Playlist duration (minutes):", 15, 120, 30, step=5)
    
    with col2:
        playlist_type = st.radio("Playlist type:", ["Emotion", "Discovery"])
        
        if playlist_type == "Discovery":
            exploration = st.slider("Exploration level (new music):", 0.0, 1.0, 0.5, step=0.1)
    
    if st.button("🎵 Create Playlist"):
        with st.spinner("Creating playlist..."):
            playlist_result = create_playlist(
                emotion,
                duration,
                "discovery" if playlist_type == "Discovery" else "emotion",
                user_id
            )
            
            if "playlist" in playlist_result:
                playlist = playlist_result['playlist']
                
                st.success("✅ Playlist Created!")
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Songs", playlist.get('total_songs', 0))
                with col2:
                    st.metric("Duration", f"{playlist.get('total_duration_minutes', 0)} min")
                with col3:
                    st.metric("Emotion", playlist.get('emotion', 'Unknown'))
                
                st.markdown("---")
                st.subheader("📋 Songs in Playlist")
                
                for idx, song in enumerate(playlist.get('songs', []), 1):
                    st.write(f"{idx}. **{song.get('title')}** by {song.get('artist')}")
            else:
                st.error(f"Error: {playlist_result.get('error')}")


def show_dashboard_page():
    """Dashboard/Statistics page"""
    st.header("📊 Dashboard & Statistics")
    
    st.info("Dashboard features will show your emotion history, listening patterns, and preferences.")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Sessions", "5", "+2")
    with col2:
        st.metric("Songs Rated", "23", "+8")
    with col3:
        st.metric("Playlists Created", "3", "+1")
    
    st.markdown("---")
    st.subheader("📈 Emotion History")
    
    # Sample data
    emotion_data = {
        'Date': pd.date_range('2024-01-01', periods=7),
        'Happy': [3, 4, 5, 4, 3, 2, 4],
        'Sad': [1, 0, 1, 0, 1, 2, 1],
        'Neutral': [2, 1, 0, 1, 2, 3, 2],
        'Angry': [0, 0, 0, 0, 1, 1, 0]
    }
    
    df = pd.DataFrame(emotion_data)
    st.line_chart(df.set_index('Date'))
    
    st.markdown("---")
    st.subheader("🎵 Most Played Songs")
    
    sample_songs = [
        {"Rank": 1, "Title": "Walking on Sunshine", "Artist": "Katrina", "Plays": 12},
        {"Rank": 2, "Title": "Good As Hell", "Artist": "Lizzo", "Plays": 10},
        {"Rank": 3, "Title": "Don't Stop Me Now", "Artist": "Queen", "Plays": 8},
    ]
    
    st.dataframe(pd.DataFrame(sample_songs), use_container_width=True)


if __name__ == "__main__":
    main()
