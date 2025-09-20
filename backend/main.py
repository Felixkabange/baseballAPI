"""
NBA Player API - Flask Application
Main application entry point for the NBA player management API.
"""

from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os

# Import blueprints
try:
    from app.api.players import players_bp
    from app.api.teams import teams_bp
except ImportError:
    # Handle relative imports when run directly
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from api.players import players_bp
    from api.teams import teams_bp

# Load environment variables
load_dotenv()

def create_app(config_name=None):
    """Application factory pattern for Flask app creation."""
    app = Flask(__name__)
    
    # Configuration
    app.config['DEBUG'] = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.config['HOST'] = os.getenv('FLASK_HOST', '127.0.0.1')
    app.config['PORT'] = int(os.getenv('FLASK_PORT', 5000))
    
    # Enable CORS for frontend communication
    CORS(app, resources={
        r"/api/*": {
            "origins": ["http://localhost:3000", "http://127.0.0.1:3000"],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    # Register blueprints
    app.register_blueprint(players_bp, url_prefix='/api')
    app.register_blueprint(teams_bp, url_prefix='/api')
    
    # Health check endpoint
    @app.route('/health')
    def health_check():
        return {'status': 'healthy', 'message': 'NBA Player API is running'}, 200
    
    # API info endpoint
    @app.route('/api')
    def api_info():
        return {
            'name': 'NBA Player API',
            'version': '1.0.0',
            'endpoints': {
                'players': '/api/players',
                'teams': '/api/teams',
                'health': '/health'
            }
        }, 200
    
    return app

# Create app instance
app = create_app()

if __name__ == '__main__':
    app.run(
        host=app.config['HOST'],
        port=app.config['PORT'],
        debug=app.config['DEBUG']
    )
