"""
Development server runner
Simple script to run the Flask development server
"""

from main import app

if __name__ == '__main__':
    print("Starting Baseball Player API Server...")
    print(f"Server will be available at http://{app.config['HOST']}:{app.config['PORT']}")
    print("API endpoints:")
    print("  GET  /api/players - List all players (supports ?sort_by=hits|hrs&order=asc|desc)")
    print("  GET  /api/players/<id> - Get specific player with LLM description")
    print("  PUT  /api/players/<id> - Update player data")
    print("  POST /api/players/<id>/description - Regenerate player description")
    print("  GET  /api/players/stats - Get aggregated player statistics")
    print("  GET  /health - Health check")
    print()
    
    app.run(
        host=app.config['HOST'],
        port=app.config['PORT'],
        debug=app.config['DEBUG']
    )
