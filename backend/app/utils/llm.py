"""
LLM Integration Utility
Generates player descriptions using a simple template-based approach.
In a production environment, this would integrate with OpenAI, Anthropic, or similar LLM APIs.
"""

import random
from typing import List
try:
    from app.models.player import BaseballPlayer
except ImportError:
    from models.player import BaseballPlayer

def generate_player_description(player: BaseballPlayer) -> str:
    """
    Generate a description for a baseball player.
    For demo purposes, this uses templates. In production, integrate with LLM APIs.
    """
    
    # Template-based descriptions for demonstration
    # In production, this would call an LLM API like OpenAI GPT, Anthropic Claude, etc.
    
    templates = [
        "{name} was a legendary {position} who dominated the game with {hits} hits and {home_runs} home runs throughout their career. With a batting average of {avg:.3f}, they were known for their {primary_skill} and {secondary_skill}.",
        
        "Hall of Famer {name} played {position} with exceptional skill, accumulating {hits} hits and {home_runs} home runs. Their {ops:.3f} OPS demonstrates their offensive prowess, particularly their ability to {strength}.",
        
        "{name}, who played {position}, was one of baseball's greatest players. Over {games} games, they collected {hits} hits and launched {home_runs} home runs, showcasing {characteristic} that made them a fan favorite.",
        
        "The great {name} was a {position} whose career statistics speak volumes: {hits} hits, {home_runs} home runs, and a {avg:.3f} batting average. They were particularly known for their {notable_trait} and {playing_style}."
    ]
    
    # Determine player characteristics based on stats
    characteristics = []
    if player.avg > 0.300:
        characteristics.extend(["exceptional contact hitting", "consistent batting", "plate discipline"])
    if player.home_runs > 500:
        characteristics.extend(["tremendous power", "home run prowess", "long-ball threat"])
    if player.stolen_bases > 200:
        characteristics.extend(["blazing speed", "base-stealing ability", "aggressive baserunning"])
    if player.walks > 1000:
        characteristics.extend(["excellent plate discipline", "keen eye for balls and strikes", "patience at the plate"])
    
    # Default characteristics if none apply
    if not characteristics:
        characteristics = ["solid fundamentals", "consistent performance", "team leadership", "clutch hitting"]
    
    # Position-specific traits
    position_traits = {
        'C': "defensive leadership behind the plate",
        '1B': "sure hands and reliable defense",
        '2B': "quick reflexes and double-play expertise", 
        '3B': "strong arm and hot corner defense",
        'SS': "exceptional range and defensive instincts",
        'LF': "solid outfield defense",
        'CF': "outstanding range in center field",
        'RF': "strong throwing arm",
        'DH': "pure hitting ability",
        'OF': "versatile outfield skills"
    }
    
    # Playing styles
    playing_styles = [
        "aggressive approach at the plate",
        "smart baseball IQ",
        "clutch performance in key moments",
        "leadership qualities",
        "work ethic and dedication",
        "ability to perform under pressure"
    ]
    
    # Select template and fill in details
    template = random.choice(templates)
    
    description = template.format(
        name=player.player_name,
        position=player.position,
        hits=player.hits,
        home_runs=player.home_runs,
        games=player.games,
        avg=player.avg,
        ops=player.ops,
        primary_skill=random.choice(characteristics),
        secondary_skill=position_traits.get(player.position, "baseball instincts"),
        strength=_get_strength_description(player),
        characteristic=_get_characteristic_description(player),
        notable_trait=random.choice(characteristics),
        playing_style=random.choice(playing_styles)
    )
    
    return description

def _get_strength_description(player: BaseballPlayer) -> str:
    """Get a description of the player's main strength."""
    if player.home_runs > 400:
        return "consistently drive the ball out of the park"
    elif player.avg > 0.300:
        return "make consistent contact and get on base"
    elif player.stolen_bases > 200:
        return "steal bases and create havoc on the basepaths"
    elif player.walks > 1000:
        return "work counts and draw walks"
    else:
        return "contribute in multiple phases of the game"

def _get_characteristic_description(player: BaseballPlayer) -> str:
    """Get a characteristic description based on player stats."""
    if player.home_runs > 600:
        return "incredible power that could change any game with one swing"
    elif player.hits > 3000:
        return "remarkable consistency that kept them productive year after year"
    elif player.avg > 0.320:
        return "exceptional hitting ability that few players in history have matched"
    elif player.stolen_bases > 300:
        return "speed and intelligence on the basepaths that terrorized opposing pitchers"
    else:
        return "well-rounded skills that made them valuable in all aspects of the game"

# For production use with actual LLM APIs:
"""
async def generate_player_description_with_llm(player: BaseballPlayer) -> str:
    \"\"\"
    Production version using actual LLM API (OpenAI, Anthropic, etc.)
    \"\"\"
    import openai  # or anthropic
    
    prompt = f\"\"\"
    Write a compelling 2-3 sentence description of baseball player {player.player_name}.
    
    Player Details:
    - Position: {player.position}
    - Career Hits: {player.hits:,}
    - Career Home Runs: {player.home_runs:,}
    - Batting Average: {player.avg:.3f}
    - Games Played: {player.games:,}
    - OPS: {player.ops:.3f}
    
    Focus on their achievements, playing style, and what made them special as a player.
    \"\"\"
    
    response = await openai.Completion.acreate(
        engine="gpt-3.5-turbo",
        prompt=prompt,
        max_tokens=150,
        temperature=0.7
    )
    
    return response.choices[0].text.strip()
"""
