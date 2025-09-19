"""
SQLite database setup and management for chess game analysis.
"""
import sqlite3
import json
from typing import List, Dict, Any
from datetime import datetime


class ChessDatabase:
    def __init__(self, db_path: str = "chess_analysis.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the database with required tables."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Games table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS games (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                game_id TEXT UNIQUE NOT NULL,
                pgn_data TEXT NOT NULL,
                downloaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                analyzed BOOLEAN DEFAULT FALSE
            )
        ''')
        
        # Analysis results table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analysis_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                game_id TEXT NOT NULL,
                move_number INTEGER NOT NULL,
                fen TEXT NOT NULL,
                evaluation REAL NOT NULL,
                best_move TEXT,
                mistake_type TEXT,
                centipawn_loss REAL,
                FOREIGN KEY (game_id) REFERENCES games (game_id)
            )
        ''')
        
        # Pattern analysis table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS patterns (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                pattern_type TEXT NOT NULL,
                frequency REAL NOT NULL,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_game(self, username: str, game_id: str, pgn_data: str) -> bool:
        """Save a downloaded game to the database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT OR REPLACE INTO games (username, game_id, pgn_data)
                VALUES (?, ?, ?)
            ''', (username, game_id, pgn_data))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return False
        finally:
            conn.close()
    
    def get_unanalyzed_games(self, username: str) -> List[Dict[str, Any]]:
        """Get games that haven't been analyzed yet."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT game_id, pgn_data FROM games 
            WHERE username = ? AND analyzed = FALSE
        ''', (username,))
        
        games = [{"game_id": row[0], "pgn_data": row[1]} for row in cursor.fetchall()]
        conn.close()
        return games
    
    def save_analysis_result(self, game_id: str, move_number: int, fen: str, 
                           evaluation: float, best_move: str, mistake_type: str, 
                           centipawn_loss: float):
        """Save analysis result for a specific position."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO analysis_results 
            (game_id, move_number, fen, evaluation, best_move, mistake_type, centipawn_loss)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (game_id, move_number, fen, evaluation, best_move, mistake_type, centipawn_loss))
        
        conn.commit()
        conn.close()
    
    def mark_game_analyzed(self, game_id: str):
        """Mark a game as analyzed."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE games SET analyzed = TRUE WHERE game_id = ?
        ''', (game_id,))
        
        conn.commit()
        conn.close()
    
    def save_pattern(self, username: str, pattern_type: str, frequency: float, description: str):
        """Save a detected pattern."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO patterns (username, pattern_type, frequency, description)
            VALUES (?, ?, ?, ?)
        ''', (username, pattern_type, frequency, description))
        
        conn.commit()
        conn.close()
    
    def get_analysis_results(self, username: str) -> List[Dict[str, Any]]:
        """Get all analysis results for a username."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT ar.*, g.username FROM analysis_results ar
            JOIN games g ON ar.game_id = g.game_id
            WHERE g.username = ?
            ORDER BY ar.move_number
        ''', (username,))
        
        columns = [description[0] for description in cursor.description]
        results = [dict(zip(columns, row)) for row in cursor.fetchall()]
        
        conn.close()
        return results