#!/usr/bin/env python3
"""
Weather Prediction Backend Server
Starts the Flask backend server with ML model integration
"""

import os
import sys
import subprocess
from pathlib import Path

def main():
    # Get the directory where this script is located
    script_dir = Path(__file__).parent
    backend_dir = script_dir / "backend"
    
    # Change to backend directory
    os.chdir(backend_dir)
    
    print("🌪️ Starting Weather Prediction Backend Server...")
    print("=" * 50)
    print("📍 Backend Directory:", backend_dir)
    print("🔧 Python Version:", sys.version)
    print("=" * 50)
    
    # Check if virtual environment exists
    venv_path = backend_dir / "venv"
    if venv_path.exists():
        print("✅ Virtual environment found")
        
        # Activate virtual environment and run Flask app
        if os.name == 'nt':  # Windows
            activate_script = venv_path / "Scripts" / "activate.bat"
            python_exe = venv_path / "Scripts" / "python.exe"
        else:  # Unix/Linux/Mac
            activate_script = venv_path / "bin" / "activate"
            python_exe = venv_path / "bin" / "python"
        
        if python_exe.exists():
            print(f"🐍 Using Python: {python_exe}")
            print("🚀 Starting Flask server...")
            print("=" * 50)
            
            # Run the Flask app
            try:
                subprocess.run([str(python_exe), "app.py"], check=True)
            except KeyboardInterrupt:
                print("\n👋 Server stopped by user")
            except subprocess.CalledProcessError as e:
                print(f"❌ Error starting server: {e}")
                sys.exit(1)
        else:
            print("❌ Python executable not found in virtual environment")
            sys.exit(1)
    else:
        print("❌ Virtual environment not found")
        print("💡 Please run: python -m venv venv")
        print("💡 Then activate it and install requirements")
        sys.exit(1)

if __name__ == "__main__":
    main()
