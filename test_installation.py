#!/usr/bin/env python3
"""
Test script to verify chess analyzer installation and dependencies.
"""
import sys
import subprocess
import importlib

def test_python_version():
    """Test if Python version is compatible."""
    print("🐍 Testing Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Compatible")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Requires Python 3.7+")
        return False

def test_dependencies():
    """Test if all required Python packages are installed."""
    print("\n📦 Testing Python dependencies...")
    
    required_packages = [
        'chess',
        'requests', 
        'click',
        'tqdm'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package} - Installed")
        except ImportError:
            print(f"❌ {package} - Missing")
            missing_packages.append(package)
    
    return len(missing_packages) == 0

def test_stockfish():
    """Test if Stockfish is available."""
    print("\n♟️  Testing Stockfish engine...")
    
    possible_paths = [
        "stockfish",
        "/usr/local/bin/stockfish",
        "/usr/bin/stockfish",
        "/opt/homebrew/bin/stockfish"
    ]
    
    for path in possible_paths:
        try:
            result = subprocess.run([path], capture_output=True, timeout=2)
            print(f"✅ Stockfish found at: {path}")
            return True
        except (subprocess.TimeoutExpired, FileNotFoundError):
            continue
    
    print("❌ Stockfish not found")
    print("   Install with: brew install stockfish (macOS) or apt-get install stockfish (Linux)")
    return False

def test_chess_com_api():
    """Test Chess.com API connectivity."""
    print("\n🌐 Testing Chess.com API connectivity...")
    
    try:
        import requests
        response = requests.get("https://api.chess.com/pub/player/magnuscarlsen", timeout=10)
        if response.status_code == 200:
            print("✅ Chess.com API - Accessible")
            return True
        else:
            print(f"❌ Chess.com API - HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Chess.com API - Connection failed: {e}")
        return False

def test_database():
    """Test SQLite database functionality."""
    print("\n🗄️  Testing database functionality...")
    
    try:
        import sqlite3
        conn = sqlite3.connect(":memory:")
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE test (id INTEGER)")
        cursor.execute("INSERT INTO test VALUES (1)")
        cursor.execute("SELECT * FROM test")
        result = cursor.fetchone()
        conn.close()
        
        if result and result[0] == 1:
            print("✅ SQLite database - Working")
            return True
        else:
            print("❌ SQLite database - Failed")
            return False
    except Exception as e:
        print(f"❌ SQLite database - Error: {e}")
        return False

def test_modules():
    """Test if all custom modules can be imported."""
    print("\n🔧 Testing custom modules...")
    
    modules = [
        'src.database',
        'src.downloader', 
        'src.analyzer',
        'src.pattern_detector',
        'src.recommender'
    ]
    
    missing_modules = []
    
    for module in modules:
        try:
            importlib.import_module(module)
            print(f"✅ {module} - Imported")
        except ImportError as e:
            print(f"❌ {module} - Import failed: {e}")
            missing_modules.append(module)
    
    return len(missing_modules) == 0

def main():
    """Run all tests."""
    print("🚀 Chess Analyzer Installation Test")
    print("=" * 40)
    
    tests = [
        test_python_version,
        test_dependencies,
        test_stockfish,
        test_chess_com_api,
        test_database,
        test_modules
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 40)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Chess analyzer is ready to use.")
        print("\nNext steps:")
        print("1. Try: python main.py download <username>")
        print("2. Try: python main.py full-analysis <username>")
    else:
        print("⚠️  Some tests failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("- Install missing packages: pip install -r requirements.txt")
        print("- Install Stockfish: brew install stockfish")
        print("- Check internet connection for API test")

if __name__ == "__main__":
    main()