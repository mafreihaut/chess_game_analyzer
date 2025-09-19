#!/usr/bin/env python3
"""
Chess Game Analyzer - Main CLI Interface

A tool to download games from Chess.com, analyze them with Stockfish,
and provide personalized learning recommendations.
"""
import click
import sys
import os
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime

# Add src directory to path
sys.path.append(str(Path(__file__).parent / "src"))

from downloader import ChessComDownloader, download_games_for_user
from analyzer import ChessAnalyzer, analyze_games_batch
from pattern_detector import PatternDetector
from recommender import LearningRecommender
from database import ChessDatabase


@click.group()
def cli():
    """Chess Game Analyzer - Improve your chess by analyzing your games."""
    pass


@cli.command()
@click.argument('username')
@click.option('--limit', '-l', default=50, help='Number of games to download (default: 50)')
@click.option('--force', '-f', is_flag=True, help='Force re-download of existing games')
def download(username: str, limit: int, force: bool):
    """Download games from Chess.com for a given username."""
    click.echo(f"Downloading games for {username}...")
    
    db = ChessDatabase()
    downloader = ChessComDownloader()
    
    # Validate username
    if not downloader.validate_username(username):
        click.echo(f"❌ Username '{username}' not found on Chess.com", err=True)
        sys.exit(1)
    
    # Download games
    games = downloader.get_user_games(username, limit)
    
    if not games:
        click.echo("❌ No games found for this username", err=True)
        sys.exit(1)
    
    # Save games to database
    saved_count = 0
    for game in games:
        if db.save_game(username, game['game_id'], game['pgn_data']):
            saved_count += 1
    
    click.echo(f"✅ Downloaded and saved {saved_count} games for {username}")
    
    # Show user stats if available
    stats = downloader.get_user_stats(username)
    if stats:
        click.echo(f"📊 User stats: {stats}")


@cli.command()
@click.argument('username')
@click.option('--depth', '-d', default=15, help='Stockfish analysis depth (default: 15)')
@click.option('--games', '-g', type=int, help='Number of games to analyze (default: all unanalyzed)')
def analyze(username: str, depth: int, games: int):
    """Analyze downloaded games with Stockfish."""
    click.echo(f"Analyzing games for {username}...")
    
    db = ChessDatabase()
    
    # Get unanalyzed games
    unanalyzed_games = db.get_unanalyzed_games(username)
    
    if not unanalyzed_games:
        click.echo("❌ No unanalyzed games found. Run 'download' first.", err=True)
        sys.exit(1)
    
    # Limit games if specified
    if games:
        unanalyzed_games = unanalyzed_games[:games]
    
    click.echo(f"📊 Analyzing {len(unanalyzed_games)} games...")
    
    # Analyze games
    analyzer = ChessAnalyzer(depth=depth)
    all_results = []
    
    try:
        for i, game in enumerate(unanalyzed_games):
            click.echo(f"Analyzing game {i+1}/{len(unanalyzed_games)}: {game['game_id']}")
            
            results = analyzer.analyze_game(game['pgn_data'], game['game_id'])
            all_results.extend(results)
            
            # Save results to database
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
            
            # Mark game as analyzed
            db.mark_game_analyzed(game['game_id'])
        
        click.echo(f"✅ Analysis complete! Found {len(all_results)} mistakes/blunders")
        
    except Exception as e:
        click.echo(f"❌ Analysis failed: {e}", err=True)
        sys.exit(1)
    finally:
        analyzer.close()


@cli.command()
@click.argument('username')
def patterns(username: str):
    """Detect patterns and weaknesses across analyzed games."""
    click.echo(f"Detecting patterns for {username}...")
    
    db = ChessDatabase()
    detector = PatternDetector()
    
    # Get analysis results
    analysis_results = db.get_analysis_results(username)
    
    if not analysis_results:
        click.echo("❌ No analysis results found. Run 'analyze' first.", err=True)
        sys.exit(1)
    
    # Detect patterns
    patterns = detector.detect_patterns(analysis_results, username)
    
    if not patterns:
        click.echo("✅ No significant patterns detected. Keep playing!")
        return
    
    # Save patterns to database
    for pattern in patterns:
        db.save_pattern(
            pattern['username'],
            pattern['pattern_type'],
            pattern['frequency'],
            pattern['description']
        )
    
    # Display results
    click.echo(f"🔍 Found {len(patterns)} patterns:")
    click.echo()
    
    summary = detector.generate_summary(patterns)
    
    click.echo(f"📊 Summary:")
    click.echo(f"  • Total patterns: {summary['total_patterns']}")
    click.echo(f"  • Critical issues: {summary['critical_issues']}")
    click.echo(f"  • High priority: {summary['high_priority']}")
    click.echo(f"  • Medium priority: {summary['medium_priority']}")
    click.echo()
    
    click.echo("🎯 Top weaknesses to work on:")
    for i, weakness in enumerate(summary['top_weaknesses'], 1):
        severity_emoji = {
            'critical': '🔴',
            'high': '🟠',
            'medium': '🟡',
            'low': '🟢'
        }.get(weakness['severity'], '⚪')
        
        click.echo(f"  {i}. {severity_emoji} {weakness['description']}")
        click.echo(f"     Recommendation: {weakness['recommendation']}")
        click.echo()


@cli.command()
@click.argument('username')
@click.option('--export', '-e', help='Export recommendations to JSON file')
def recommend(username: str, export: str):
    """Generate learning recommendations based on detected patterns."""
    click.echo(f"Generating recommendations for {username}...")
    
    db = ChessDatabase()
    detector = PatternDetector()
    recommender = LearningRecommender()
    
    # Get analysis results and detect patterns
    analysis_results = db.get_analysis_results(username)
    
    if not analysis_results:
        click.echo("❌ No analysis results found. Run 'analyze' first.", err=True)
        sys.exit(1)
    
    patterns = detector.detect_patterns(analysis_results, username)
    
    if not patterns:
        click.echo("✅ No significant weaknesses detected. Keep up the good work!")
        return
    
    # Generate recommendations
    recommendations = recommender.recommend_resources(patterns)
    
    if not recommendations:
        click.echo("❌ No recommendations generated.", err=True)
        return
    
    # Display recommendations
    click.echo(f"📚 Learning Recommendations for {username}")
    click.echo("=" * 50)
    click.echo()
    
    for i, rec in enumerate(recommendations, 1):
        priority_emoji = {
            'critical': '🔴',
            'high': '🟠',
            'medium': '🟡'
        }.get(rec['priority'], '⚪')
        
        click.echo(f"{i}. {priority_emoji} {rec['pattern']['description']}")
        click.echo(f"   Priority: {rec['priority'].upper()}")
        click.echo(f"   Action Plan: {rec['action_plan']}")
        click.echo()
        
        click.echo("   📖 Recommended Resources:")
        for resource in rec['resources']:
            click.echo(f"   • {resource['title']} ({resource['type']})")
            click.echo(f"     {resource['description']}")
            click.echo(f"     Time: {resource['time_commitment']}")
            if resource.get('url'):
                click.echo(f"     URL: {resource['url']}")
            click.echo()
    
    # Generate study plan
    study_plan = recommender.generate_study_plan(recommendations)
    
    click.echo("📅 Weekly Study Plan")
    click.echo("=" * 20)
    click.echo()
    
    for day_plan in study_plan['study_schedule']:
        click.echo(f"{day_plan['day']}: {day_plan['focus']} ({day_plan['time']})")
        for activity in day_plan['activities']:
            click.echo(f"  • {activity}")
        click.echo()
    
    click.echo(f"⏱️  Total time per week: {study_plan['estimated_time_per_week']}")
    click.echo()
    
    click.echo("🎯 Weekly Goals:")
    for goal in study_plan['weekly_goals']:
        click.echo(f"  • {goal}")
    click.echo()
    
    # Export if requested
    if export:
        recommender.export_recommendations(recommendations, export)
        click.echo(f"💾 Recommendations exported to {export}")


@cli.command()
@click.argument('username')
def full_analysis(username: str):
    """Run complete analysis: download, analyze, detect patterns, and recommend."""
    click.echo(f"🚀 Running full analysis for {username}...")
    click.echo()
    
    # Step 1: Download games
    click.echo("📥 Step 1: Downloading games...")
    ctx = click.Context(download)
    ctx.invoke(download, username=username, limit=50, force=False)
    click.echo()
    
    # Step 2: Analyze games
    click.echo("🔍 Step 2: Analyzing games...")
    ctx = click.Context(analyze)
    ctx.invoke(analyze, username=username, depth=15, games=None)
    click.echo()
    
    # Step 3: Detect patterns
    click.echo("🎯 Step 3: Detecting patterns...")
    ctx = click.Context(patterns)
    ctx.invoke(patterns, username=username)
    click.echo()
    
    # Step 4: Generate recommendations
    click.echo("📚 Step 4: Generating recommendations...")
    ctx = click.Context(recommend)
    ctx.invoke(recommend, username=username, export=f"{username}_recommendations.json")
    
    click.echo()
    click.echo("✅ Full analysis complete!")
    click.echo(f"📊 Check {username}_recommendations.json for detailed recommendations")


@cli.command()
def status():
    """Show status of the chess analyzer database."""
    db = ChessDatabase()
    
    # Get database stats
    import sqlite3
    conn = sqlite3.connect(db.db_path)
    cursor = conn.cursor()
    
    # Count games by username
    cursor.execute('SELECT username, COUNT(*) FROM games GROUP BY username')
    users = cursor.fetchall()
    
    # Count analyzed games
    cursor.execute('SELECT COUNT(*) FROM games WHERE analyzed = TRUE')
    analyzed_count = cursor.fetchone()[0]
    
    # Count total games
    cursor.execute('SELECT COUNT(*) FROM games')
    total_games = cursor.fetchone()[0]
    
    # Count analysis results
    cursor.execute('SELECT COUNT(*) FROM analysis_results')
    analysis_count = cursor.fetchone()[0]
    
    conn.close()
    
    click.echo("📊 Chess Analyzer Database Status")
    click.echo("=" * 35)
    click.echo()
    click.echo(f"Total games: {total_games}")
    click.echo(f"Analyzed games: {analyzed_count}")
    click.echo(f"Analysis results: {analysis_count}")
    click.echo()
    
    if users:
        click.echo("👥 Users in database:")
        for username, count in users:
            analyzed = sum(1 for u, c in users if u == username)  # Simplified
            click.echo(f"  • {username}: {count} games")
    else:
        click.echo("No users in database. Run 'download <username>' to get started.")


if __name__ == '__main__':
    cli()