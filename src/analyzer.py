"""
Stockfish analysis engine for evaluating chess positions and identifying mistakes.
"""
import chess
import chess.pgn
import chess.engine
from typing import List, Dict, Any, Optional, Tuple
import io
import subprocess
import platform
import os


class ChessAnalyzer:
    def __init__(self, stockfish_path: Optional[str] = None, depth: int = 15):
        """
        Initialize the chess analyzer with Stockfish engine.
        
        Args:
            stockfish_path: Path to Stockfish executable (auto-detect if None)
            depth: Analysis depth for Stockfish
        """
        self.depth = depth
        self.stockfish_path = stockfish_path or self._find_stockfish()
        self.engine = None
        
        if not self.stockfish_path:
            raise RuntimeError("Stockfish not found. Please install Stockfish or provide path.")
    
    def _find_stockfish(self) -> Optional[str]:
        """Try to find Stockfish executable on the system."""
        possible_paths = [
            "stockfish",
            "/usr/local/bin/stockfish",
            "/usr/bin/stockfish",
            "/opt/homebrew/bin/stockfish",
            "C:\\Program Files\\Stockfish\\stockfish.exe",
            "C:\\Program Files (x86)\\Stockfish\\stockfish.exe"
        ]
        
        for path in possible_paths:
            try:
                if platform.system() == "Windows":
                    subprocess.run([path], capture_output=True, timeout=1)
                else:
                    subprocess.run(["which", path], capture_output=True, timeout=1)
                return path
            except (subprocess.TimeoutExpired, FileNotFoundError):
                continue
        
        return None
    
    def _get_engine(self) -> chess.engine.SimpleEngine:
        """Get or create Stockfish engine instance."""
        if self.engine is None:
            self.engine = chess.engine.SimpleEngine.popen_uci(self.stockfish_path)
        return self.engine
    
    def analyze_game(self, pgn_data: str, game_id: str) -> List[Dict[str, Any]]:
        """
        Analyze a complete game and identify mistakes.
        
        Args:
            pgn_data: PGN string of the game
            game_id: Unique identifier for the game
            
        Returns:
            List of analysis results for each position
        """
        try:
            pgn_io = io.StringIO(pgn_data)
            game = chess.pgn.read_game(pgn_io)
            
            if not game:
                print(f"Failed to parse PGN for game {game_id}")
                return []
            
            board = game.board()
            analysis_results = []
            
            # Determine which player to analyze (assume analyzing the first player)
            player_color = chess.WHITE if game.headers.get('White', '').lower() != 'unknown' else chess.BLACK
            
            move_number = 0
            for move in game.mainline_moves():
                board.push(move)
                move_number += 1
                
                # Only analyze positions after the player's moves
                if board.turn != player_color:
                    continue
                
                analysis = self._analyze_position(board, move_number, game_id)
                if analysis:
                    analysis_results.append(analysis)
            
            return analysis_results
            
        except Exception as e:
            print(f"Error analyzing game {game_id}: {e}")
            return []
    
    def _analyze_position(self, board: chess.Board, move_number: int, game_id: str) -> Optional[Dict[str, Any]]:
        """
        Analyze a single position and determine if it's a mistake.
        
        Args:
            board: Current chess position
            move_number: Move number in the game
            game_id: Game identifier
            
        Returns:
            Analysis result dictionary or None if no significant mistake
        """
        try:
            engine = self._get_engine()
            
            # Get the last move made
            if not board.move_stack:
                return None
            
            last_move = board.move_stack[-1]
            
            # Analyze the position
            info = engine.analyse(board, chess.engine.Limit(depth=self.depth))
            evaluation = info["score"].white().score(mate_score=10000)
            
            # Pop the last move to analyze the previous position
            board.pop()
            
            # Analyze the position before the move
            info_before = engine.analyse(board, chess.engine.Limit(depth=self.depth))
            evaluation_before = info_before["score"].white().score(mate_score=10000)
            
            # Push the move back
            board.push(last_move)
            
            # Calculate centipawn loss
            centipawn_loss = abs(evaluation_before - evaluation)
            
            # Determine if this is a significant mistake
            mistake_type = self._classify_mistake(centipawn_loss, evaluation)
            
            if mistake_type:
                return {
                    'game_id': game_id,
                    'move_number': move_number,
                    'fen': board.fen(),
                    'evaluation': evaluation,
                    'best_move': str(info_before.get('pv', [None])[0]) if info_before.get('pv') else None,
                    'mistake_type': mistake_type,
                    'centipawn_loss': centipawn_loss,
                    'move_played': str(last_move)
                }
            
            return None
            
        except Exception as e:
            print(f"Error analyzing position at move {move_number}: {e}")
            return None
    
    def _classify_mistake(self, centipawn_loss: float, evaluation: float) -> Optional[str]:
        """
        Classify the type of mistake based on centipawn loss.
        
        Args:
            centipawn_loss: Centipawn loss from the mistake
            evaluation: Current position evaluation
            
        Returns:
            Mistake type string or None if not significant
        """
        if centipawn_loss < 50:  # Less than 0.5 pawns
            return None
        elif centipawn_loss < 200:  # 0.5-2 pawns
            return "mistake"
        elif centipawn_loss < 500:  # 2-5 pawns
            return "blunder"
        else:  # More than 5 pawns
            return "major_blunder"
    
    def analyze_opening(self, pgn_data: str) -> Dict[str, Any]:
        """
        Analyze the opening phase of a game.
        
        Args:
            pgn_data: PGN string of the game
            
        Returns:
            Opening analysis results
        """
        try:
            pgn_io = io.StringIO(pgn_data)
            game = chess.pgn.read_game(pgn_io)
            
            if not game:
                return {}
            
            board = game.board()
            opening_moves = []
            
            # Analyze first 10 moves
            for i, move in enumerate(game.mainline_moves()):
                if i >= 20:  # First 10 moves (20 half-moves)
                    break
                
                board.push(move)
                opening_moves.append(str(move))
            
            # Basic opening analysis
            opening_name = self._identify_opening(opening_moves)
            
            return {
                'opening_name': opening_name,
                'opening_moves': opening_moves,
                'opening_length': len(opening_moves)
            }
            
        except Exception as e:
            print(f"Error analyzing opening: {e}")
            return {}
    
    def _identify_opening(self, moves: List[str]) -> str:
        """
        Identify the opening based on move sequence.
        
        Args:
            moves: List of moves in algebraic notation
            
        Returns:
            Opening name
        """
        # Simple opening identification based on first few moves
        opening_patterns = {
            "e4 e5": "King's Pawn Game",
            "e4 c5": "Sicilian Defense",
            "e4 e6": "French Defense",
            "e4 c6": "Caro-Kann Defense",
            "d4 d5": "Queen's Pawn Game",
            "d4 Nf6": "Indian Defense",
            "Nf3": "Réti Opening",
            "c4": "English Opening"
        }
        
        move_string = " ".join(moves[:4])  # First 2 moves
        
        for pattern, name in opening_patterns.items():
            if move_string.startswith(pattern):
                return name
        
        return "Unknown Opening"
    
    def analyze_endgame(self, pgn_data: str) -> Dict[str, Any]:
        """
        Analyze the endgame phase of a game.
        
        Args:
            pgn_data: PGN string of the game
            
        Returns:
            Endgame analysis results
        """
        try:
            pgn_io = io.StringIO(pgn_data)
            game = chess.pgn.read_game(pgn_io)
            
            if not game:
                return {}
            
            board = game.board()
            total_moves = len(list(game.mainline_moves()))
            
            # Replay game to find endgame phase
            game = chess.pgn.read_game(io.StringIO(pgn_data))
            board = game.board()
            
            endgame_moves = []
            move_count = 0
            
            for move in game.mainline_moves():
                board.push(move)
                move_count += 1
                
                # Consider endgame as last 20 moves or when few pieces remain
                if move_count > total_moves - 20 or len(board.piece_map()) <= 8:
                    endgame_moves.append(str(move))
            
            return {
                'endgame_length': len(endgame_moves),
                'total_moves': total_moves,
                'endgame_moves': endgame_moves[-10:] if endgame_moves else []  # Last 10 moves
            }
            
        except Exception as e:
            print(f"Error analyzing endgame: {e}")
            return {}
    
    def close(self):
        """Close the Stockfish engine."""
        if self.engine:
            self.engine.quit()
            self.engine = None


def analyze_games_batch(games: List[Dict[str, Any]], username: str) -> List[Dict[str, Any]]:
    """
    Analyze a batch of games for a user.
    
    Args:
        games: List of game dictionaries with pgn_data
        username: Username being analyzed
        
    Returns:
        List of all analysis results
    """
    analyzer = ChessAnalyzer()
    all_results = []
    
    try:
        for i, game in enumerate(games):
            print(f"Analyzing game {i+1}/{len(games)}: {game['game_id']}")
            
            results = analyzer.analyze_game(game['pgn_data'], game['game_id'])
            all_results.extend(results)
            
            # Add opening and endgame analysis
            opening_analysis = analyzer.analyze_opening(game['pgn_data'])
            endgame_analysis = analyzer.analyze_endgame(game['pgn_data'])
            
            # Store additional analysis in results
            for result in results:
                result['opening_analysis'] = opening_analysis
                result['endgame_analysis'] = endgame_analysis
        
        return all_results
        
    finally:
        analyzer.close()