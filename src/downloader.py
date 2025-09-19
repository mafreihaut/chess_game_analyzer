"""
Chess.com API integration for downloading PGN files.
"""
import requests
import time
from typing import List, Dict, Any
from datetime import datetime, timedelta
import chess.pgn
import io


class ChessComDownloader:
    def __init__(self):
        self.base_url = "https://api.chess.com/pub"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'ChessAnalyzer/1.0 (Educational Purpose)'
        })
    
    def get_user_games(self, username: str, limit: int = 50) -> List[Dict[str, Any]]:
        """
        Download recent games for a given username.
        
        Args:
            username: Chess.com username
            limit: Maximum number of games to download
            
        Returns:
            List of game dictionaries with game_id and pgn_data
        """
        games = []
        
        # Get archives (monthly game lists)
        archives_url = f"{self.base_url}/player/{username}/games/archives"
        
        try:
            response = self.session.get(archives_url)
            response.raise_for_status()
            archives = response.json()['archives']
            
            # Get games from recent months (most recent first)
            for archive_url in reversed(archives[-3:]):  # Last 3 months
                if len(games) >= limit:
                    break
                    
                monthly_games = self._get_monthly_games(archive_url, limit - len(games))
                games.extend(monthly_games)
                
                # Rate limiting
                time.sleep(0.1)
                
        except requests.exceptions.RequestException as e:
            print(f"Error fetching games for {username}: {e}")
            return []
        
        return games[:limit]
    
    def _get_monthly_games(self, archive_url: str, limit: int) -> List[Dict[str, Any]]:
        """Get games from a specific month archive."""
        try:
            response = self.session.get(archive_url)
            response.raise_for_status()
            data = response.json()
            
            games = []
            for game_data in data['games'][:limit]:
                if 'pgn' in game_data:
                    # Extract game ID from URL or create one
                    game_id = self._extract_game_id(game_data)
                    
                    games.append({
                        'game_id': game_id,
                        'pgn_data': game_data['pgn'],
                        'url': game_data.get('url', ''),
                        'time_control': game_data.get('time_control', ''),
                        'rated': game_data.get('rated', False)
                    })
            
            return games
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching monthly games from {archive_url}: {e}")
            return []
    
    def _extract_game_id(self, game_data: Dict[str, Any]) -> str:
        """Extract or generate a unique game ID."""
        url = game_data.get('url', '')
        if url:
            # Extract ID from URL like "https://www.chess.com/game/live/123456789"
            parts = url.split('/')
            if len(parts) > 0:
                return parts[-1]
        
        # Generate ID from game data
        white = game_data.get('white', {}).get('username', 'unknown')
        black = game_data.get('black', {}).get('username', 'unknown')
        timestamp = game_data.get('end_time', int(time.time()))
        
        return f"{white}_{black}_{timestamp}"
    
    def validate_username(self, username: str) -> bool:
        """Check if a username exists on Chess.com."""
        try:
            url = f"{self.base_url}/player/{username}"
            response = self.session.get(url)
            return response.status_code == 200
        except requests.exceptions.RequestException:
            return False
    
    def get_user_stats(self, username: str) -> Dict[str, Any]:
        """Get basic user statistics."""
        try:
            url = f"{self.base_url}/player/{username}/stats"
            response = self.session.get(url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching stats for {username}: {e}")
            return {}


def download_games_for_user(username: str, limit: int = 50) -> List[Dict[str, Any]]:
    """
    Convenience function to download games for a user.
    
    Args:
        username: Chess.com username
        limit: Maximum number of games to download
        
    Returns:
        List of game dictionaries
    """
    downloader = ChessComDownloader()
    
    if not downloader.validate_username(username):
        print(f"Username '{username}' not found on Chess.com")
        return []
    
    print(f"Downloading games for {username}...")
    games = downloader.get_user_games(username, limit)
    print(f"Downloaded {len(games)} games")
    
    return games