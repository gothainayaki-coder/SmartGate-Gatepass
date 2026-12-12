"""
WSGI Entry Point for Production Hosting
Supports Gunicorn, Waitress, PythonAnywhere, Render, Railway, and Fly.io.
"""

from app import app, ensure_db_ready

ensure_db_ready()
application = app

if __name__ == "__main__":
    app.run()
