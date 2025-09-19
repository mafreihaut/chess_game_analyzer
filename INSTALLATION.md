# Chess Game Analyzer - Installation Guide

## Quick Start

1. **Install Dependencies**:
   ```bash
   pip3 install -r requirements.txt
   ```

2. **Install Stockfish**:
   ```bash
   # macOS
   brew install stockfish
   
   # Linux (Ubuntu/Debian)
   sudo apt-get install stockfish
   
   # Linux (CentOS/RHEL)
   sudo yum install stockfish
   ```

3. **Test Installation**:
   ```bash
   python3 test_installation.py
   ```

4. **Run Analysis**:
   ```bash
   python3 main.py full-analysis <username>
   ```

## Detailed Installation

### Step 1: Python Dependencies

Install the required Python packages:

```bash
pip3 install python-chess==1.999
pip3 install requests==2.31.0
pip3 install stockfish==4.0.0
pip3 install click==8.1.7
pip3 install tqdm==4.66.1
```

Or install all at once:
```bash
pip3 install -r requirements.txt
```

### Step 2: Stockfish Chess Engine

Stockfish is required for game analysis. Install it using your system's package manager:

#### macOS (using Homebrew)
```bash
brew install stockfish
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install stockfish
```

#### Linux (CentOS/RHEL/Fedora)
```bash
sudo yum install stockfish
# or
sudo dnf install stockfish
```

#### Windows
1. Download Stockfish from: https://stockfishchess.org/download/
2. Extract to a folder (e.g., `C:\stockfish\`)
3. Add the folder to your PATH environment variable
4. Or modify `src/analyzer.py` to include the full path

#### Manual Installation (if package manager fails)
1. Download Stockfish binary from: https://stockfishchess.org/download/
2. Place in `/usr/local/bin/` or add to PATH
3. Make executable: `chmod +x stockfish`

### Step 3: Verify Installation

Run the test script to verify everything is working:

```bash
python3 test_installation.py
```

You should see:
```
🎉 All tests passed! Chess analyzer is ready to use.
```

### Step 4: First Analysis

Try analyzing a well-known player's games:

```bash
python3 main.py full-analysis magnuscarlsen
```

## Troubleshooting

### Common Issues

#### 1. "Stockfish not found"
- **Solution**: Install Stockfish using package manager
- **Alternative**: Download binary and add to PATH
- **Check**: Run `which stockfish` or `stockfish` in terminal

#### 2. "No module named 'chess'"
- **Solution**: Install dependencies: `pip3 install -r requirements.txt`
- **Check**: Run `python3 -c "import chess; print('OK')"`

#### 3. "Chess.com API connection failed"
- **Solution**: Check internet connection
- **Alternative**: Try again later (rate limiting)

#### 4. "Username not found"
- **Solution**: Use a valid Chess.com username
- **Test**: Check username at https://www.chess.com/member/[username]

#### 5. "Permission denied" (macOS/Linux)
- **Solution**: Make scripts executable: `chmod +x main.py`
- **Alternative**: Run with `python3 main.py` instead of `./main.py`

### Performance Tips

#### For Faster Analysis
- Reduce Stockfish depth: `--depth 10` (default is 15)
- Analyze fewer games: `--games 10`
- Use lower depth for initial analysis

#### For Better Analysis
- Increase Stockfish depth: `--depth 20`
- Analyze more games: `--limit 100`
- Run analysis multiple times to build patterns

### System Requirements

- **Python**: 3.7 or higher
- **Memory**: 2GB+ RAM (for Stockfish analysis)
- **Storage**: 100MB+ free space (for database and games)
- **Internet**: Required for Chess.com API

### Advanced Configuration

#### Custom Stockfish Path
If Stockfish is installed in a non-standard location, modify `src/analyzer.py`:

```python
analyzer = ChessAnalyzer(stockfish_path="/path/to/stockfish")
```

#### Database Location
The SQLite database is created in the current directory as `chess_analysis.db`. To change location, modify `src/database.py`.

#### API Rate Limiting
Chess.com has rate limits. The tool includes delays, but you can:
- Reduce `--limit` for fewer games
- Wait between requests
- Use the tool during off-peak hours

## Next Steps

After successful installation:

1. **Read the README**: `cat README.md`
2. **Try the example**: `python3 example_usage.py`
3. **Analyze your games**: `python3 main.py full-analysis <your_username>`
4. **Check status**: `python3 main.py status`

## Support

If you encounter issues:

1. Run `python3 test_installation.py` to diagnose problems
2. Check the troubleshooting section above
3. Verify all dependencies are installed correctly
4. Ensure Stockfish is accessible from command line

## Features Overview

- ✅ Download games from Chess.com
- ✅ Analyze positions with Stockfish
- ✅ Detect patterns and weaknesses
- ✅ Generate learning recommendations
- ✅ Local SQLite database storage
- ✅ Command-line interface
- ✅ Export results to JSON

The tool is ready to help you improve your chess game!