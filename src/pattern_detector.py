"""
Pattern detection system for identifying recurring weaknesses across multiple games.
"""
from typing import List, Dict, Any, Tuple
from collections import defaultdict, Counter
import statistics
import chess
import chess.pgn
import io


class PatternDetector:
    def __init__(self):
        self.pattern_thresholds = {
            'mistake_frequency': 0.3,  # 30% of games
            'blunder_frequency': 0.2,  # 20% of games
            'opening_consistency': 0.5,  # 50% consistency
            'endgame_weakness': 0.4,   # 40% of games
            'tactical_weakness': 0.35  # 35% of games
        }
    
    def detect_patterns(self, analysis_results: List[Dict[str, Any]], username: str) -> List[Dict[str, Any]]:
        """
        Detect patterns across multiple games for a user.
        
        Args:
            analysis_results: List of analysis results from all games
            username: Username being analyzed
            
        Returns:
            List of detected patterns
        """
        if not analysis_results:
            return []
        
        patterns = []
        
        # Group results by game
        games_data = self._group_by_game(analysis_results)
        
        # Detect different types of patterns
        patterns.extend(self._detect_mistake_patterns(games_data, username))
        patterns.extend(self._detect_tactical_patterns(games_data, username))
        patterns.extend(self._detect_opening_patterns(games_data, username))
        patterns.extend(self._detect_endgame_patterns(games_data, username))
        patterns.extend(self._detect_time_patterns(games_data, username))
        
        # Sort patterns by severity and frequency
        patterns.sort(key=lambda x: (x['severity'], x['frequency']), reverse=True)
        
        return patterns[:10]  # Return top 10 patterns
    
    def _group_by_game(self, analysis_results: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
        """Group analysis results by game ID."""
        games_data = defaultdict(list)
        for result in analysis_results:
            games_data[result['game_id']].append(result)
        return dict(games_data)
    
    def _detect_mistake_patterns(self, games_data: Dict[str, List[Dict[str, Any]]], username: str) -> List[Dict[str, Any]]:
        """Detect patterns in mistakes and blunders."""
        patterns = []
        total_games = len(games_data)
        
        # Count games with different types of mistakes
        mistake_games = set()
        blunder_games = set()
        major_blunder_games = set()
        
        mistake_counts = defaultdict(int)
        blunder_counts = defaultdict(int)
        
        for game_id, results in games_data.items():
            game_has_mistake = False
            game_has_blunder = False
            
            for result in results:
                mistake_type = result.get('mistake_type', '')
                
                if mistake_type == 'mistake':
                    mistake_games.add(game_id)
                    game_has_mistake = True
                    mistake_counts[result.get('move_number', 0)] += 1
                
                elif mistake_type in ['blunder', 'major_blunder']:
                    blunder_games.add(game_id)
                    game_has_blunder = True
                    blunder_counts[result.get('move_number', 0)] += 1
                
                if mistake_type == 'major_blunder':
                    major_blunder_games.add(game_id)
        
        # Analyze mistake frequency
        mistake_frequency = len(mistake_games) / total_games
        blunder_frequency = len(blunder_games) / total_games
        major_blunder_frequency = len(major_blunder_games) / total_games
        
        if mistake_frequency >= self.pattern_thresholds['mistake_frequency']:
            patterns.append({
                'pattern_type': 'frequent_mistakes',
                'frequency': mistake_frequency,
                'severity': 'medium',
                'description': f"Makes mistakes in {mistake_frequency:.1%} of games",
                'recommendation': 'Focus on calculation and position evaluation',
                'username': username
            })
        
        if blunder_frequency >= self.pattern_thresholds['blunder_frequency']:
            patterns.append({
                'pattern_type': 'frequent_blunders',
                'frequency': blunder_frequency,
                'severity': 'high',
                'description': f"Makes blunders in {blunder_frequency:.1%} of games",
                'recommendation': 'Improve tactical awareness and double-check moves',
                'username': username
            })
        
        # Detect move number patterns
        if mistake_counts:
            most_common_mistake_move = max(mistake_counts.items(), key=lambda x: x[1])
            if most_common_mistake_move[1] >= 3:  # At least 3 games
                patterns.append({
                    'pattern_type': 'mistake_timing',
                    'frequency': most_common_mistake_move[1] / total_games,
                    'severity': 'medium',
                    'description': f"Often makes mistakes around move {most_common_mistake_move[0]}",
                    'recommendation': 'Pay extra attention during this phase of the game',
                    'username': username
                })
        
        return patterns
    
    def _detect_tactical_patterns(self, games_data: Dict[str, List[Dict[str, Any]]], username: str) -> List[Dict[str, Any]]:
        """Detect tactical weaknesses."""
        patterns = []
        total_games = len(games_data)
        
        # Analyze centipawn losses
        centipawn_losses = []
        tactical_blunders = 0
        
        for game_id, results in games_data.items():
            game_losses = []
            for result in results:
                loss = result.get('centipawn_loss', 0)
                game_losses.append(loss)
                
                if loss > 300:  # Major tactical error
                    tactical_blunders += 1
            
            if game_losses:
                centipawn_losses.extend(game_losses)
        
        if centipawn_losses:
            avg_loss = statistics.mean(centipawn_losses)
            max_loss = max(centipawn_losses)
            
            if avg_loss > 150:  # Average loss > 1.5 pawns
                patterns.append({
                    'pattern_type': 'high_centipawn_loss',
                    'frequency': tactical_blunders / total_games,
                    'severity': 'high',
                    'description': f"Average centipawn loss of {avg_loss:.0f} ({avg_loss/100:.1f} pawns)",
                    'recommendation': 'Study tactical puzzles and improve calculation',
                    'username': username
                })
            
            if max_loss > 500:  # At least one major blunder
                patterns.append({
                    'pattern_type': 'major_tactical_errors',
                    'frequency': 1.0,  # Present in analysis
                    'severity': 'critical',
                    'description': f"Has made moves losing {max_loss/100:.1f} pawns",
                    'recommendation': 'Critical: Focus on basic tactics and piece safety',
                    'username': username
                })
        
        return patterns
    
    def _detect_opening_patterns(self, games_data: Dict[str, List[Dict[str, Any]]], username: str) -> List[Dict[str, Any]]:
        """Detect opening-related patterns."""
        patterns = []
        
        # Analyze opening consistency
        opening_names = []
        opening_mistakes = 0
        total_games = len(games_data)
        
        for game_id, results in games_data.items():
            if results:
                opening_analysis = results[0].get('opening_analysis', {})
                opening_name = opening_analysis.get('opening_name', 'Unknown')
                opening_names.append(opening_name)
                
                # Check for early mistakes (first 10 moves)
                early_mistakes = [r for r in results if r.get('move_number', 0) <= 10]
                if early_mistakes:
                    opening_mistakes += 1
        
        # Opening variety analysis
        opening_counter = Counter(opening_names)
        most_common_opening = opening_counter.most_common(1)[0] if opening_counter else None
        
        if most_common_opening and most_common_opening[1] / total_games > 0.6:
            patterns.append({
                'pattern_type': 'limited_opening_repertoire',
                'frequency': most_common_opening[1] / total_games,
                'severity': 'low',
                'description': f"Plays {most_common_opening[0]} in {most_common_opening[1]}/{total_games} games",
                'recommendation': 'Expand opening repertoire for better variety',
                'username': username
            })
        
        # Opening mistakes
        opening_mistake_frequency = opening_mistakes / total_games
        if opening_mistake_frequency >= 0.3:
            patterns.append({
                'pattern_type': 'opening_mistakes',
                'frequency': opening_mistake_frequency,
                'severity': 'medium',
                'description': f"Makes mistakes in opening in {opening_mistake_frequency:.1%} of games",
                'recommendation': 'Study opening principles and common traps',
                'username': username
            })
        
        return patterns
    
    def _detect_endgame_patterns(self, games_data: Dict[str, List[Dict[str, Any]]], username: str) -> List[Dict[str, Any]]:
        """Detect endgame-related patterns."""
        patterns = []
        total_games = len(games_data)
        
        endgame_mistakes = 0
        endgame_blunders = 0
        
        for game_id, results in games_data.items():
            # Check for mistakes in later moves (endgame phase)
            endgame_results = [r for r in results if r.get('move_number', 0) > 30]
            
            for result in endgame_results:
                mistake_type = result.get('mistake_type', '')
                if mistake_type == 'mistake':
                    endgame_mistakes += 1
                elif mistake_type in ['blunder', 'major_blunder']:
                    endgame_blunders += 1
        
        if endgame_mistakes > 0:
            endgame_frequency = endgame_mistakes / total_games
            if endgame_frequency >= 0.3:
                patterns.append({
                    'pattern_type': 'endgame_weakness',
                    'frequency': endgame_frequency,
                    'severity': 'medium',
                    'description': f"Makes endgame mistakes in {endgame_frequency:.1%} of games",
                    'recommendation': 'Study basic endgame principles and techniques',
                    'username': username
                })
        
        if endgame_blunders > 0:
            patterns.append({
                'pattern_type': 'endgame_blunders',
                'frequency': endgame_blunders / total_games,
                'severity': 'high',
                'description': f"Makes endgame blunders in {endgame_blunders}/{total_games} games",
                'recommendation': 'Critical: Focus on endgame fundamentals',
                'username': username
            })
        
        return patterns
    
    def _detect_time_patterns(self, games_data: Dict[str, List[Dict[str, Any]]], username: str) -> List[Dict[str, Any]]:
        """Detect time-related patterns (placeholder for future implementation)."""
        patterns = []
        
        # This would require time control data from Chess.com
        # For now, we'll analyze move complexity patterns
        
        complex_position_mistakes = 0
        total_games = len(games_data)
        
        for game_id, results in games_data.items():
            for result in results:
                # Simple heuristic: positions with many pieces are more complex
                fen = result.get('fen', '')
                if fen:
                    board = chess.Board(fen)
                    piece_count = len(board.piece_map())
                    
                    if piece_count > 20 and result.get('mistake_type') in ['blunder', 'major_blunder']:
                        complex_position_mistakes += 1
        
        if complex_position_mistakes > 0:
            patterns.append({
                'pattern_type': 'complex_position_weakness',
                'frequency': complex_position_mistakes / total_games,
                'severity': 'medium',
                'description': f"Makes mistakes in complex positions",
                'recommendation': 'Practice calculation in complicated positions',
                'username': username
            })
        
        return patterns
    
    def generate_summary(self, patterns: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate a summary of detected patterns."""
        if not patterns:
            return {
                'total_patterns': 0,
                'critical_issues': 0,
                'high_priority': 0,
                'medium_priority': 0,
                'top_weaknesses': []
            }
        
        severity_counts = Counter(p['severity'] for p in patterns)
        
        # Get top 5 weaknesses
        top_weaknesses = patterns[:5]
        
        return {
            'total_patterns': len(patterns),
            'critical_issues': severity_counts.get('critical', 0),
            'high_priority': severity_counts.get('high', 0),
            'medium_priority': severity_counts.get('medium', 0),
            'low_priority': severity_counts.get('low', 0),
            'top_weaknesses': top_weaknesses
        }