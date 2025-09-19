# Chess Game Analyzer

A comprehensive chess analysis tool that downloads games from Chess.com, analyzes them with Stockfish, and provides personalized learning recommendations to help you improve your chess skills.

## Features

- **Game Download**: Download PGN files from Chess.com API for any username
- **Stockfish Analysis**: Deep analysis of positions to identify mistakes and blunders
- **Pattern Detection**: Identify recurring weaknesses across multiple games
- **Learning Recommendations**: Personalized study plans and resource suggestions
- **Local Storage**: SQLite database for storing games and analysis results
- **Command Line Interface**: Easy-to-use CLI for all operations

## Installation

### Prerequisites

1. **Python 3.7+**
2. **Stockfish Chess Engine**: Download from [Stockfish website](https://stockfishchess.org/download/)

### Setup

1. Clone or download this repository
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Install Stockfish:
   - **macOS**: `brew install stockfish`
   - **Linux**: `sudo apt-get install stockfish` or `sudo yum install stockfish`
   - **Windows**: Download from [Stockfish website](https://stockfishchess.org/download/)

## Usage

### Basic Commands

```bash
# Download games for a user
python main.py download <username>

# Analyze downloaded games
python main.py analyze <username>

# Detect patterns and weaknesses
python main.py patterns <username>

# Generate learning recommendations
python main.py recommend <username>

# Run complete analysis (all steps)
python main.py full-analysis <username>

# Check database status
python main.py status
```

### Example Workflow

```bash
# Analyze Magnus Carlsen's recent games (if public)
python main.py full-analysis magnuscarlsen

# This will:
# 1. Download 50 recent games
# 2. Analyze each position with Stockfish (depth 15)
# 3. Detect patterns and weaknesses
# 4. Generate personalized learning recommendations
# 5. Export results to magnuscarlsen_recommendations.json
```

### Advanced Options

```bash
# Download more games
python main.py download <username> --limit 100

# Use deeper analysis
python main.py analyze <username> --depth 20

# Analyze specific number of games
python main.py analyze <username> --games 10

# Export recommendations to file
python main.py recommend <username> --export my_recommendations.json
```

## How It Works

### 1. Game Download (`src/downloader.py`)
- Connects to Chess.com API
- Downloads PGN files for specified username
- Handles rate limiting and error cases
- Stores games in local SQLite database

### 2. Game Analysis (`src/analyzer.py`)
- Uses Stockfish engine for position evaluation
- Identifies mistakes, blunders, and major blunders
- Analyzes opening, middlegame, and endgame phases
- Calculates centipawn loss for each mistake

### 3. Pattern Detection (`src/pattern_detector.py`)
- Analyzes mistakes across multiple games
- Identifies recurring weaknesses:
  - Frequent tactical mistakes
  - Opening errors
  - Endgame weaknesses
  - Time management issues
- Categorizes patterns by severity

### 4. Learning Recommendations (`src/recommender.py`)
- Maps weaknesses to specific learning resources
- Provides curated study materials:
  - Chess.com tactics trainer
  - Opening databases
  - Endgame training
  - Calculation exercises
- Generates weekly study plans

### 5. Database Storage (`src/database.py`)
- SQLite database for local storage
- Stores games, analysis results, and patterns
- Enables incremental analysis and tracking

## Analysis Categories

The tool identifies and categorizes mistakes into:

- **Tactical Blunders**: Major piece losses, missed combinations
- **Opening Mistakes**: Poor development, falling into traps
- **Endgame Errors**: King and pawn endgames, basic mates
- **Positional Mistakes**: Poor piece placement, weak pawn structures
- **Time Management**: Mistakes under time pressure

## Learning Resources

The recommender provides access to:

- **Interactive Training**: Chess.com tactics, endgame trainer
- **Books**: Classic chess literature and modern guides
- **Databases**: Opening explorers and master game databases
- **Video Courses**: Structured learning programs
- **Practice Tools**: Calculation trainers and visualization exercises

## Database Schema

The SQLite database includes:

- `games`: Downloaded PGN files and metadata
- `analysis_results`: Stockfish analysis for each position
- `patterns`: Detected weaknesses and their frequencies

## Troubleshooting

### Stockfish Not Found
If you get "Stockfish not found" error:
1. Install Stockfish using package manager or download binary
2. Add Stockfish to your PATH
3. Or specify path: Modify `analyzer.py` to include your Stockfish path

### API Rate Limiting
Chess.com API has rate limits. The tool includes delays, but if you encounter issues:
- Reduce the number of games downloaded
- Wait between requests
- Use the `--limit` option to download fewer games

### Memory Issues
For large analysis jobs:
- Analyze games in smaller batches
- Use `--games` option to limit analysis
- Consider reducing Stockfish depth

## Contributing

This is a basic implementation that can be extended with:

- GUI interface
- More sophisticated pattern detection
- Integration with other chess platforms (Lichess, etc.)
- Advanced statistical analysis
- Machine learning for pattern recognition

## License

This project is for educational purposes. Please respect Chess.com's terms of service and rate limits when using their API.

## Disclaimer

This tool is designed for educational and personal improvement purposes. Always respect the terms of service of Chess.com and other platforms when downloading games.