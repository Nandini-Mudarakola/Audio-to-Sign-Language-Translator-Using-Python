"""
Vercel serverless function entry point for Django application.
This file is required for Vercel to properly route requests to your Django app.
"""
import os
import sys
from pathlib import Path

# Add the project root to Python path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

# Set Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'A2SL.settings')

# Import Django WSGI application
from django.core.wsgi import get_wsgi_application

# Vercel expects this variable to be named 'app'
app = get_wsgi_application()
