"""
Run script for the Finance Tracker Flask application
Run this file to start the web server: python run.py
"""
import sys
import os
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from api.app import app

if __name__ == '__main__':
    # Get port from environment variable (for cloud platforms) or use default
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)

