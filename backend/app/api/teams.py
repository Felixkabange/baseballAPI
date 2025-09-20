"""
Teams API Endpoints
Basic team information endpoints for the baseball API. 
"""

from flask import Blueprint, jsonify

teams_bp = Blueprint('teams', __name__)

@teams_bp.route('/teams', methods=['GET'])
def get_teams():
    """Get basic team information based on player positions."""
    
    # Since the API doesn't provide team data, we'll provide position information
    positions_info = {
        'positions': {
            'C': {'name': 'Catcher', 'description': 'The player who crouches behind home plate'},
            '1B': {'name': 'First Baseman', 'description': 'Defends first base'},
            '2B': {'name': 'Second Baseman', 'description': 'Defends second base'},
            '3B': {'name': 'Third Baseman', 'description': 'Defends third base'},
            'SS': {'name': 'Shortstop', 'description': 'Defends between second and third base'},
            'LF': {'name': 'Left Fielder', 'description': 'Defends left field'},
            'CF': {'name': 'Center Fielder', 'description': 'Defends center field'},
            'RF': {'name': 'Right Fielder', 'description': 'Defends right field'},
            'DH': {'name': 'Designated Hitter', 'description': 'Bats instead of pitcher'},
            'OF': {'name': 'Outfielder', 'description': 'General outfield position'}
        }
    }
    
    return jsonify(positions_info), 200
