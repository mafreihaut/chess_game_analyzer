#!/usr/bin/env python3
"""
Example usage of the Chess Game Analyzer.

This script demonstrates how to use the analyzer programmatically
without the CLI interface.
"""
import sys
from pathlib import Path

# Add src directory to path
sys.path.append(str(Path(__file__).parent / "src"))

from downloader import ChessComDownloader
from analyzer import ChessAnalyzer
from pattern_detector import PatternDetector
from recommender import LearningRecommender
from database import ChessDatabase


def analyze_user_games(username: str, limit: int = 10):
    """
    Complete analysis workflow for a user.
    
    Args:
        username: Chess.com username
        limit: Number of games to analyze
    """
    print(f"🚀 Starting analysis for {username}")
    print("=" * 50)
    
    # Initialize components
    db = ChessDatabase()
    downloader = ChessComDownloader()
    analyzer = ChessAnalyzer(depth=12)  # Lower depth for faster analysis
    detector = PatternDetector()
    recommender = LearningRecommender()
    
    try:
        # Step 1: Download games
        print(f"📥 Step 1: Downloading {limit} games for {username}...")
        
        if not downloader.validate_username(username):
            print(f"❌ Username '{username}' not found on Chess.com")
            return
        
        games = downloader.get_user_games(username, limit)
        
        if not games:
            print("❌ No games found")
            return
        
        # Save games to database
        for game in games:
            db.save_game(username, game['game_id'], game['pgn_data'])
        
        print(f"✅ Downloaded {len(games)} games")
        
        # Step 2: Analyze games
        print(f"\n🔍 Step 2: Analyzing games with Stockfish...")
        
        all_results = []
        for i, game in enumerate(games):
            print(f"  Analyzing game {i+1}/{len(games)}: {game['game_id']}")
            
            results = analyzer.analyze_game(game['pgn_data'], game['game_id'])
            all_results.extend(results)
            
            # Save results
            for result in results:
                db.save_analysis_result(
                    result['game_id'],
                    result['move_number'],
                    result['fen'],
                    result['evaluation'],
                    result['best_move'],
                    result['mistake_type'],
                    result['centipawn_loss']
                )
            
            db.mark_game_analyzed(game['game_id'])
        
        print(f"✅ Analysis complete! Found {len(all_results)} mistakes/blunders")
        
        # Step 3: Detect patterns
        print(f"\n🎯 Step 3: Detecting patterns...")
        
        patterns = detector.detect_patterns(all_results, username)
        
        if not patterns:
            print("✅ No significant patterns detected")
            return
        
        # Save patterns
        for pattern in patterns:
            db.save_pattern(
                pattern['username'],
                pattern['pattern_type'],
                pattern['frequency'],
                pattern['description']
            )
        
        print(f"✅ Found {len(patterns)} patterns")
        
        # Step 4: Generate recommendations
        print(f"\n📚 Step 4: Generating recommendations...")
        
        recommendations = recommender.recommend_resources(patterns)
        
        if not recommendations:
            print("✅ No recommendations needed")
            return
        
        # Display results
        print(f"\n📊 Analysis Results for {username}")
        print("=" * 40)
        
        # Show top patterns
        print("\n🔍 Top Weaknesses Detected:")
        for i, pattern in enumerate(patterns[:5], 1):
            severity_emoji = {
                'critical': '🔴',
                'high': '🟠', 
                'medium': '🟡',
                'low': '🟢'
            }.get(pattern['severity'], '⚪')
            
            print(f"  {i}. {severity_emoji} {pattern['description']}")
            print(f"     Frequency: {pattern['frequency']:.1%}")
            print(f"     Recommendation: {pattern['recommendation']}")
            print()
        
        # Show recommendations
        print("📚 Learning Recommendations:")
        for i, rec in enumerate(recommendations[:3], 1):
            priority_emoji = {
                'critical': '🔴',
                'high': '🟠',
                'medium': '🟡'
            }.get(rec['priority'], '⚪')
            
            print(f"  {i}. {priority_emoji} {rec['pattern']['description']}")
            print(f"     Priority: {rec['priority'].upper()}")
            print(f"     Action: {rec['action_plan']}")
            
            if rec['resources']:
                print(f"     Resources:")
                for resource in rec['resources'][:2]:
                    print(f"       • {resource['title']}")
            print()
        
        # Generate study plan
        study_plan = recommender.generate_study_plan(recommendations)
        
        print("📅 Weekly Study Plan:")
        print(f"  Total time per week: {study_plan['estimated_time_per_week']}")
        print("  Schedule:")
        
        for day_plan in study_plan['study_schedule'][:5]:  # Show first 5 days
            print(f"    {day_plan['day']}: {day_plan['focus']} ({day_plan['time']})")
        
        print(f"\n🎯 Weekly Goals:")
        for goal in study_plan['weekly_goals']:
            print(f"  • {goal}")
        
        print(f"\n✅ Analysis complete! Check the database for detailed results.")
        
    except Exception as e:
        print(f"❌ Analysis failed: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        analyzer.close()


def main():
    """Main function with example usage."""
    print("♟️  Chess Game Analyzer - Example Usage")
    print("=" * 45)
    
    # Example: Analyze a well-known player (if their games are public)
    # Note: Replace with a real username whose games are publicly accessible
    example_username = "magnuscarlsen"  # World Champion - games should be public
    
    print(f"Analyzing games for: {example_username}")
    print("Note: This will analyze the last 10 games")
    print()
    
    try:
        analyze_user_games(example_username, limit=10)
    except KeyboardInterrupt:
        print("\n⏹️  Analysis interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Make sure you have:")
        print("1. Installed all dependencies: pip install -r requirements.txt")
        print("2. Installed Stockfish: brew install stockfish")
        print("3. Internet connection for Chess.com API")


if __name__ == "__main__":
    main()