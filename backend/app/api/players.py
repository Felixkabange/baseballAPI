"""
Baseball Players API Endpoints
Handles all player-related API operations including fetching, sorting, and editing.
"""

from flask import Blueprint, jsonify, request
import requests
from typing import List, Dict, Any
try:
    from app.models.player import BaseballPlayer
    from app.utils.llm import generate_player_description
except ImportError:
    from models.player import BaseballPlayer
    from utils.llm import generate_player_description

players_bp = Blueprint('players', __name__) 

# In-memory storage for edited players (in production, use a database)
edited_players = {}

@players_bp.route('/players', methods=['GET'])
def get_players():
    """
    Get all baseball players from the external API.
    Supports sorting by hits or home runs.
    
    Query Parameters:
    - sort_by: 'hits' or 'hrs' (default: 'hits')
    - order: 'desc' or 'asc' (default: 'desc')
    """
    try:
        # Fetch data from external API
        response = requests.get('https://api.hirefraction.com/api/test/baseball')
        response.raise_for_status()
        
        api_data = response.json()
        
        # Convert to our data model
        players = []
        for i, player_data in enumerate(api_data):
            player = BaseballPlayer.from_api_data(player_data)
            player.id = i + 1  # Assign unique ID
            
            # Check if this player has been edited
            if player.id in edited_players:
                # Merge edited data
                edited_data = edited_players[player.id]
                for key, value in edited_data.items():
                    if hasattr(player, key):
                        setattr(player, key, value)
            
            players.append(player)
        
        # Handle sorting
        sort_by = request.args.get('sort_by', 'hits').lower()
        order = request.args.get('order', 'desc').lower()
        
        if sort_by == 'hrs':
            players.sort(key=lambda p: p.home_runs, reverse=(order == 'desc'))
        else:  # Default to hits
            players.sort(key=lambda p: p.hits, reverse=(order == 'desc'))
        
        # Convert to response format
        player_list = [player.to_dict() for player in players]
        
        return jsonify({
            'players': player_list,
            'total': len(player_list),
            'sorted_by': sort_by,
            'order': order
        }), 200
        
    except requests.RequestException as e:
        return jsonify({
            'error': 'Failed to fetch player data',
            'details': str(e)
        }), 500
    except Exception as e:
        return jsonify({
            'error': 'Internal server error',
            'details': str(e)
        }), 500

@players_bp.route('/players/<int:player_id>', methods=['GET'])
def get_player(player_id: int):
    """Get a specific player by ID with LLM-generated description."""
    try:
        # Fetch all players to find the specific one
        response = requests.get('https://api.hirefraction.com/api/test/baseball')
        response.raise_for_status()
        
        api_data = response.json()
        
        if player_id < 1 or player_id > len(api_data):
            return jsonify({'error': 'Player not found'}), 404
        
        # Get the specific player (adjust for 0-based indexing)
        player_data = api_data[player_id - 1]
        player = BaseballPlayer.from_api_data(player_data)
        player.id = player_id
        
        # Check if this player has been edited
        if player.id in edited_players:
            edited_data = edited_players[player.id]
            for key, value in edited_data.items():
                if hasattr(player, key):
                    setattr(player, key, value)
        
        # Generate description if not already present
        if not player.description:
            try:
                player.description = generate_player_description(player)
                # Save the generated description
                if player.id not in edited_players:
                    edited_players[player.id] = {}
                edited_players[player.id]['description'] = player.description
            except Exception as e:
                print(f"Failed to generate description for {player.player_name}: {e}")
                player.description = f"Hall of Fame player {player.player_name} played {player.position} and had an outstanding career with {player.hits} hits and {player.home_runs} home runs."
        
        return jsonify(player.to_dict()), 200
        
    except requests.RequestException as e:
        return jsonify({
            'error': 'Failed to fetch player data',
            'details': str(e)
        }), 500
    except Exception as e:
        return jsonify({
            'error': 'Internal server error',
            'details': str(e)
        }), 500

@players_bp.route('/players/<int:player_id>', methods=['PUT'])
def update_player(player_id: int):
    """Update a player's information."""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Fetch the original player to validate existence
        response = requests.get('https://api.hirefraction.com/api/test/baseball')
        response.raise_for_status()
        
        api_data = response.json()
        
        if player_id < 1 or player_id > len(api_data):
            return jsonify({'error': 'Player not found'}), 404
        
        # Initialize edited player data if not exists
        if player_id not in edited_players:
            edited_players[player_id] = {}
        
        # Update allowed fields
        allowed_fields = [
            'player_name', 'position', 'games', 'at_bat', 'runs', 'hits',
            'doubles', 'triples', 'home_runs', 'rbis', 'walks', 'strikeouts',
            'stolen_bases', 'caught_stealing', 'avg', 'obp', 'slg', 'ops', 'description'
        ]
        
        updated_fields = []
        for field, value in data.items():
            if field in allowed_fields:
                edited_players[player_id][field] = value
                updated_fields.append(field)
        
        if not updated_fields:
            return jsonify({'error': 'No valid fields to update'}), 400
        
        # Get updated player data
        original_player = BaseballPlayer.from_api_data(api_data[player_id - 1])
        original_player.id = player_id
        
        # Apply edits
        for key, value in edited_players[player_id].items():
            if hasattr(original_player, key):
                setattr(original_player, key, value)
        
        return jsonify({
            'message': f'Player {original_player.player_name} updated successfully',
            'updated_fields': updated_fields,
            'player': original_player.to_dict()
        }), 200
        
    except requests.RequestException as e:
        return jsonify({
            'error': 'Failed to fetch player data',
            'details': str(e)
        }), 500
    except Exception as e:
        return jsonify({
            'error': 'Internal server error',
            'details': str(e)
        }), 500

@players_bp.route('/players/<int:player_id>/description', methods=['POST'])
def regenerate_description(player_id: int):
    """Regenerate LLM description for a specific player."""
    try:
        # Fetch the player
        response = requests.get('https://api.hirefraction.com/api/test/baseball')
        response.raise_for_status()
        
        api_data = response.json()
        
        if player_id < 1 or player_id > len(api_data):
            return jsonify({'error': 'Player not found'}), 404
        
        player_data = api_data[player_id - 1]
        player = BaseballPlayer.from_api_data(player_data)
        player.id = player_id
        
        # Apply any edits
        if player.id in edited_players:
            for key, value in edited_players[player.id].items():
                if hasattr(player, key):
                    setattr(player, key, value)
        
        # Generate new description
        try:
            new_description = generate_player_description(player)
            
            # Save the new description
            if player.id not in edited_players:
                edited_players[player.id] = {}
            edited_players[player.id]['description'] = new_description
            
            return jsonify({
                'message': 'Description regenerated successfully',
                'description': new_description
            }), 200
            
        except Exception as e:
            return jsonify({
                'error': 'Failed to generate description',
                'details': str(e)
            }), 500
        
    except requests.RequestException as e:
        return jsonify({
            'error': 'Failed to fetch player data',
            'details': str(e)
        }), 500
    except Exception as e:
        return jsonify({
            'error': 'Internal server error',
            'details': str(e)
        }), 500

@players_bp.route('/players/stats', methods=['GET'])
def get_player_stats():
    """Get aggregated statistics about all players."""
    try:
        response = requests.get('https://api.hirefraction.com/api/test/baseball')
        response.raise_for_status()
        
        api_data = response.json()
        players = [BaseballPlayer.from_api_data(data) for data in api_data]
        
        stats = {
            'total_players': len(players),
            'total_hits': sum(p.hits for p in players),
            'total_home_runs': sum(p.home_runs for p in players),
            'avg_hits': sum(p.hits for p in players) / len(players) if players else 0,
            'avg_home_runs': sum(p.home_runs for p in players) / len(players) if players else 0,
            'top_hitter': max(players, key=lambda p: p.hits).player_name if players else None,
            'top_home_run_hitter': max(players, key=lambda p: p.home_runs).player_name if players else None,
            'positions': list(set(p.position for p in players))
        }
        
        return jsonify(stats), 200
        
    except requests.RequestException as e:
        return jsonify({
            'error': 'Failed to fetch player data',
            'details': str(e)
        }), 500
    except Exception as e:
        return jsonify({
            'error': 'Internal server error',
            'details': str(e)
        }), 500
