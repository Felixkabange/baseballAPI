"""
Baseball Player Data Models
Defines the data structure for baseball players and their statistics.
"""

from dataclasses import dataclass, asdict
from typing import Optional, Dict, Any, Union
import json

@dataclass
class BaseballPlayer:
    """Baseball Player data model based on the API structure."""
    
    player_name: str
    position: str
    games: int
    at_bat: int
    runs: int
    hits: int
    doubles: int  # "Double (2B)"
    triples: int  # "third baseman" 
    home_runs: int  # "home run"
    rbis: int  # "run batted in"
    walks: int  # "a walk"
    strikeouts: int
    stolen_bases: int  # "stolen base"
    caught_stealing: Union[int, str]  # Can be int or "--"
    avg: float  # "AVG"
    obp: float  # "On-base Percentage"
    slg: float  # "Slugging Percentage"
    ops: float  # "On-base Plus Slugging"
    
    # Optional fields for editing/enhancement
    id: Optional[int] = None
    description: Optional[str] = None
    
    @classmethod
    def from_api_data(cls, data: Dict[str, Any]) -> 'BaseballPlayer':
        """Create player instance from API data structure."""
        # Handle the "Caught stealing" field which can be "--"
        caught_stealing = data.get("Caught stealing", 0)
        if caught_stealing == "--":
            caught_stealing = 0
        else:
            try:
                caught_stealing = int(caught_stealing)
            except (ValueError, TypeError):
                caught_stealing = 0
        
        return cls(
            player_name=data.get("Player name", ""),
            position=data.get("position", ""),
            games=data.get("Games", 0),
            at_bat=data.get("At-bat", 0),
            runs=data.get("Runs", 0),
            hits=data.get("Hits", 0),
            doubles=data.get("Double (2B)", 0),
            triples=data.get("third baseman", 0),  # This seems to be triples in the API
            home_runs=data.get("home run", 0),
            rbis=data.get("run batted in", 0),
            walks=data.get("a walk", 0),
            strikeouts=data.get("Strikeouts", 0),
            stolen_bases=data.get("stolen base", 0),
            caught_stealing=caught_stealing,
            avg=data.get("AVG", 0.0),
            obp=data.get("On-base Percentage", 0.0),
            slg=data.get("Slugging Percentage", 0.0),
            ops=data.get("On-base Plus Slugging", 0.0)
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert player instance to dictionary."""
        return asdict(self)
    
    def to_json(self) -> str:
        """Convert player instance to JSON string."""
        return json.dumps(self.to_dict())
    
    def to_api_format(self) -> Dict[str, Any]:
        """Convert back to original API format for consistency."""
        return {
            "Player name": self.player_name,
            "position": self.position,
            "Games": self.games,
            "At-bat": self.at_bat,
            "Runs": self.runs,
            "Hits": self.hits,
            "Double (2B)": self.doubles,
            "third baseman": self.triples,
            "home run": self.home_runs,
            "run batted in": self.rbis,
            "a walk": self.walks,
            "Strikeouts": self.strikeouts,
            "stolen base": self.stolen_bases,
            "Caught stealing": self.caught_stealing,
            "AVG": self.avg,
            "On-base Percentage": self.obp,
            "Slugging Percentage": self.slg,
            "On-base Plus Slugging": self.ops
        }
    
    def __str__(self) -> str:
        return f"{self.player_name} ({self.position}) - {self.hits} hits, {self.home_runs} HRs"
