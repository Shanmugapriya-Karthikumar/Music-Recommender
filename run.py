#!/usr/bin/env python
"""
Main entry point - Run this to start the entire application
Usage: python run.py
"""

import subprocess
import sys
import time
import os
from pathlib import Path

def run_backend():
    """Start the Flask backend server"""
    print("\n" + "="*60)
    print("🎵 Starting Backend API Server...")
    print("="*60)
    
    backend_path = Path(__file__).parent / 'backend' / 'api.py'
    
    try:
        subprocess.Popen(
            [sys.executable, str(backend_path)],
            cwd=str(Path(__file__).parent),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        print("✅ Backend started (PID shown above)")
        print("📡 API running at http://localhost:5000")
    except Exception as e:
        print(f"❌ Error starting backend: {e}")
        return False
    
    return True


def run_frontend():
    """Start the Streamlit frontend"""
    print("\n" + "="*60)
    print("🎨 Starting Frontend (Streamlit)...")
    print("="*60)
    
    frontend_path = Path(__file__).parent / 'frontend' / 'app.py'
    
    try:
        subprocess.Popen(
            [sys.executable, '-m', 'streamlit', 'run', str(frontend_path)],
            cwd=str(Path(__file__).parent),
        )
        print("✅ Frontend started")
        print("🌐 Open browser at http://localhost:8501")
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")
        return False
    
    return True


def main():
    """Main entry point"""
    print("""
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║      🎵 Emotion-Based Music Recommender 🎵              ║
    ║                                                           ║
    ║            Starting Application...                        ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """)
    
    # Check if running in virtual environment
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("⚠️  WARNING: Not running in a virtual environment!")
        print("   It's recommended to activate your venv first:")
        if sys.platform == 'win32':
            print("   venv\\Scripts\\activate")
        else:
            print("   source venv/bin/activate")
        print()
    
    # Start backend
    if not run_backend():
        print("\n❌ Failed to start backend")
        sys.exit(1)
    
    # Wait for backend to initialize
    print("\n⏳ Waiting for backend to initialize...")
    time.sleep(3)
    
    # Start frontend
    if not run_frontend():
        print("\n❌ Failed to start frontend")
        sys.exit(1)
    
    print("\n" + "="*60)
    print("✨ Application Started Successfully!")
    print("="*60)
    print("\n📍 Access the application:")
    print("   🌐 Frontend: http://localhost:8501")
    print("   📡 API: http://localhost:5000")
    print("\n💡 Tips:")
    print("   - Allow browser permissions for camera/microphone")
    print("   - Start with Text Analysis if you're new")
    print("   - Rate songs to improve recommendations")
    print("\n⏹️  Press Ctrl+C to stop the application")
    print("\n")
    
    try:
        # Keep the script running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n🛑 Stopping application...")
        print("✅ Shutdown complete. Goodbye! 👋")


if __name__ == '__main__':
    main()
