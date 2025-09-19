"""
Learning resource recommendation system based on identified weaknesses.
"""
from typing import List, Dict, Any
import json
from datetime import datetime


class LearningRecommender:
    def __init__(self):
        """Initialize the recommender with learning resources database."""
        self.resources = self._load_learning_resources()
    
    def _load_learning_resources(self) -> Dict[str, List[Dict[str, str]]]:
        """Load learning resources database."""
        return {
            'tactical_awareness': [
                {
                    'title': 'Chess.com Tactics Trainer',
                    'type': 'Interactive Puzzles',
                    'url': 'https://www.chess.com/tactics',
                    'description': 'Daily tactical puzzles to improve pattern recognition',
                    'difficulty': 'All levels',
                    'time_commitment': '10-30 minutes daily'
                },
                {
                    'title': 'ChessTempo Tactics',
                    'type': 'Interactive Puzzles',
                    'url': 'https://chesstempo.com/',
                    'description': 'Comprehensive tactics training with spaced repetition',
                    'difficulty': 'All levels',
                    'time_commitment': '15-45 minutes daily'
                },
                {
                    'title': 'Chess Tactics for Students',
                    'type': 'Book',
                    'url': 'https://www.amazon.com/Chess-Tactics-Students-Bruce-Pandolfini/dp/1889323036',
                    'description': 'Classic book with progressive tactical exercises',
                    'difficulty': 'Beginner to Intermediate',
                    'time_commitment': 'Study sessions'
                }
            ],
            'opening_principles': [
                {
                    'title': 'Chess.com Opening Explorer',
                    'type': 'Database',
                    'url': 'https://www.chess.com/explorer',
                    'description': 'Explore master games and opening theory',
                    'difficulty': 'All levels',
                    'time_commitment': 'As needed'
                },
                {
                    'title': 'Lichess Opening Database',
                    'type': 'Database',
                    'url': 'https://lichess.org/analysis',
                    'description': 'Free opening database with master games',
                    'difficulty': 'All levels',
                    'time_commitment': 'As needed'
                },
                {
                    'title': 'Understanding Chess Openings',
                    'type': 'Video Course',
                    'url': 'https://www.chess.com/lessons/understanding-chess-openings',
                    'description': 'Learn opening principles and common patterns',
                    'difficulty': 'Beginner to Intermediate',
                    'time_commitment': '2-3 hours'
                }
            ],
            'endgame_fundamentals': [
                {
                    'title': 'Chess.com Endgame Trainer',
                    'type': 'Interactive Training',
                    'url': 'https://www.chess.com/endgame',
                    'description': 'Practice essential endgame positions',
                    'difficulty': 'All levels',
                    'time_commitment': '15-30 minutes daily'
                },
                {
                    'title': 'Silman\'s Complete Endgame Course',
                    'type': 'Book',
                    'url': 'https://www.amazon.com/Silmans-Complete-Endgame-Course-Jeremy/dp/1890085105',
                    'description': 'Comprehensive endgame guide from beginner to master',
                    'difficulty': 'All levels',
                    'time_commitment': 'Study sessions'
                },
                {
                    'title': 'Basic Endgames - Chess.com Lessons',
                    'type': 'Video Course',
                    'url': 'https://www.chess.com/lessons/basic-endgames',
                    'description': 'Learn king and pawn endgames',
                    'difficulty': 'Beginner',
                    'time_commitment': '1-2 hours'
                }
            ],
            'calculation_improvement': [
                {
                    'title': 'Chess.com Calculation Trainer',
                    'type': 'Interactive Training',
                    'url': 'https://www.chess.com/calculation',
                    'description': 'Practice calculating variations and combinations',
                    'difficulty': 'Intermediate to Advanced',
                    'time_commitment': '20-40 minutes daily'
                },
                {
                    'title': 'Think Like a Grandmaster',
                    'type': 'Book',
                    'url': 'https://www.amazon.com/Think-Like-Grandmaster-Alexander-Kotov/dp/4871878200',
                    'description': 'Classic book on chess thinking and calculation',
                    'difficulty': 'Intermediate to Advanced',
                    'time_commitment': 'Study sessions'
                },
                {
                    'title': 'Visualization Training',
                    'type': 'Exercise',
                    'url': 'https://www.chess.com/lessons/visualization',
                    'description': 'Improve ability to visualize positions',
                    'difficulty': 'All levels',
                    'time_commitment': '10-20 minutes daily'
                }
            ],
            'positional_understanding': [
                {
                    'title': 'Chess.com Position Trainer',
                    'type': 'Interactive Training',
                    'url': 'https://www.chess.com/position',
                    'description': 'Learn positional concepts and strategic play',
                    'difficulty': 'Intermediate to Advanced',
                    'time_commitment': '20-30 minutes daily'
                },
                {
                    'title': 'My System',
                    'type': 'Book',
                    'url': 'https://www.amazon.com/My-System-Aaron-Nimzowitsch/dp/4871875520',
                    'description': 'Classic work on positional chess principles',
                    'difficulty': 'Intermediate to Advanced',
                    'time_commitment': 'Study sessions'
                },
                {
                    'title': 'Positional Chess Lessons',
                    'type': 'Video Course',
                    'url': 'https://www.chess.com/lessons/positional-chess',
                    'description': 'Learn about pawn structures, piece placement, and plans',
                    'difficulty': 'Intermediate',
                    'time_commitment': '2-3 hours'
                }
            ],
            'time_management': [
                {
                    'title': 'Blitz and Bullet Training',
                    'type': 'Practice',
                    'url': 'https://www.chess.com/play/online',
                    'description': 'Practice quick decision making in time pressure',
                    'difficulty': 'All levels',
                    'time_commitment': '10-30 minutes daily'
                },
                {
                    'title': 'Time Management in Chess',
                    'type': 'Article',
                    'url': 'https://www.chess.com/article/view/time-management-in-chess',
                    'description': 'Learn how to manage time effectively in games',
                    'difficulty': 'All levels',
                    'time_commitment': '15 minutes reading'
                }
            ],
            'general_improvement': [
                {
                    'title': 'Chess.com Lessons',
                    'type': 'Video Course',
                    'url': 'https://www.chess.com/lessons',
                    'description': 'Comprehensive chess lessons for all levels',
                    'difficulty': 'All levels',
                    'time_commitment': 'Variable'
                },
                {
                    'title': 'Lichess Learn',
                    'type': 'Interactive Course',
                    'url': 'https://lichess.org/learn',
                    'description': 'Free interactive chess course',
                    'difficulty': 'Beginner to Intermediate',
                    'time_commitment': 'Variable'
                },
                {
                    'title': 'Chess Fundamentals',
                    'type': 'Book',
                    'url': 'https://www.amazon.com/Chess-Fundamentals-Jose-Raul-Capablanca/dp/4871878414',
                    'description': 'Classic introduction to chess by Capablanca',
                    'difficulty': 'Beginner',
                    'time_commitment': 'Study sessions'
                }
            ]
        }
    
    def recommend_resources(self, patterns: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Generate learning resource recommendations based on detected patterns.
        
        Args:
            patterns: List of detected patterns
            
        Returns:
            List of recommendations with resources
        """
        recommendations = []
        
        # Map pattern types to resource categories
        pattern_mapping = {
            'frequent_blunders': 'tactical_awareness',
            'major_tactical_errors': 'tactical_awareness',
            'high_centipawn_loss': 'tactical_awareness',
            'opening_mistakes': 'opening_principles',
            'limited_opening_repertoire': 'opening_principles',
            'endgame_weakness': 'endgame_fundamentals',
            'endgame_blunders': 'endgame_fundamentals',
            'complex_position_weakness': 'calculation_improvement',
            'mistake_timing': 'time_management',
            'frequent_mistakes': 'general_improvement'
        }
        
        # Group patterns by severity
        critical_patterns = [p for p in patterns if p.get('severity') == 'critical']
        high_patterns = [p for p in patterns if p.get('severity') == 'high']
        medium_patterns = [p for p in patterns if p.get('severity') == 'medium']
        
        # Generate recommendations for critical issues first
        for pattern in critical_patterns[:3]:  # Top 3 critical issues
            category = pattern_mapping.get(pattern['pattern_type'], 'general_improvement')
            resources = self.resources.get(category, self.resources['general_improvement'])
            
            recommendations.append({
                'priority': 'critical',
                'pattern': pattern,
                'category': category,
                'resources': resources[:2],  # Top 2 resources
                'action_plan': self._generate_action_plan(pattern, category)
            })
        
        # Generate recommendations for high priority issues
        for pattern in high_patterns[:2]:  # Top 2 high priority issues
            category = pattern_mapping.get(pattern['pattern_type'], 'general_improvement')
            resources = self.resources.get(category, self.resources['general_improvement'])
            
            recommendations.append({
                'priority': 'high',
                'pattern': pattern,
                'category': category,
                'resources': resources[:2],
                'action_plan': self._generate_action_plan(pattern, category)
            })
        
        # Generate recommendations for medium priority issues
        for pattern in medium_patterns[:2]:  # Top 2 medium priority issues
            category = pattern_mapping.get(pattern['pattern_type'], 'general_improvement')
            resources = self.resources.get(category, self.resources['general_improvement'])
            
            recommendations.append({
                'priority': 'medium',
                'pattern': pattern,
                'category': category,
                'resources': resources[:1],  # Top 1 resource
                'action_plan': self._generate_action_plan(pattern, category)
            })
        
        return recommendations
    
    def _generate_action_plan(self, pattern: Dict[str, Any], category: str) -> str:
        """Generate a specific action plan for a pattern."""
        pattern_type = pattern['pattern_type']
        frequency = pattern['frequency']
        
        action_plans = {
            'frequent_blunders': f"Focus on tactical training for {int(frequency * 100)}% of your games. Practice puzzles daily.",
            'major_tactical_errors': "Critical: Start with basic tactics. Focus on piece safety and simple combinations.",
            'high_centipawn_loss': "Improve calculation skills. Take more time to calculate variations before moving.",
            'opening_mistakes': "Study opening principles. Learn common traps and typical development patterns.",
            'endgame_weakness': "Practice basic endgames daily. Focus on king and pawn endgames first.",
            'endgame_blunders': "Critical: Master fundamental endgames before playing complex positions.",
            'complex_position_weakness': "Practice calculation in complicated positions. Use visualization exercises.",
            'mistake_timing': "Be extra careful during the identified phase. Consider time management.",
            'frequent_mistakes': "General improvement needed. Focus on fundamentals and consistent practice."
        }
        
        return action_plans.get(pattern_type, "Focus on general chess improvement through consistent practice.")
    
    def generate_study_plan(self, recommendations: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate a comprehensive study plan based on recommendations.
        
        Args:
            recommendations: List of recommendations
            
        Returns:
            Study plan dictionary
        """
        if not recommendations:
            return {
                'total_recommendations': 0,
                'study_schedule': [],
                'weekly_goals': [],
                'monthly_goals': []
            }
        
        # Create weekly study schedule
        weekly_schedule = []
        daily_time = 30  # minutes
        
        # Prioritize critical and high priority items
        critical_items = [r for r in recommendations if r['priority'] == 'critical']
        high_items = [r for r in recommendations if r['priority'] == 'high']
        medium_items = [r for r in recommendations if r['priority'] == 'medium']
        
        # Monday - Tactical training
        if any(r['category'] == 'tactical_awareness' for r in critical_items + high_items):
            weekly_schedule.append({
                'day': 'Monday',
                'focus': 'Tactical Training',
                'time': '20 minutes',
                'activities': ['Chess.com Tactics Trainer', 'ChessTempo']
            })
        
        # Tuesday - Opening study
        if any(r['category'] == 'opening_principles' for r in critical_items + high_items):
            weekly_schedule.append({
                'day': 'Tuesday',
                'focus': 'Opening Study',
                'time': '15 minutes',
                'activities': ['Opening Explorer', 'Review games']
            })
        
        # Wednesday - Endgame practice
        if any(r['category'] == 'endgame_fundamentals' for r in critical_items + high_items):
            weekly_schedule.append({
                'day': 'Wednesday',
                'focus': 'Endgame Practice',
                'time': '15 minutes',
                'activities': ['Endgame Trainer', 'Basic positions']
            })
        
        # Thursday - Calculation training
        if any(r['category'] == 'calculation_improvement' for r in critical_items + high_items):
            weekly_schedule.append({
                'day': 'Thursday',
                'focus': 'Calculation Training',
                'time': '20 minutes',
                'activities': ['Visualization exercises', 'Complex puzzles']
            })
        
        # Friday - Positional understanding
        if any(r['category'] == 'positional_understanding' for r in medium_items):
            weekly_schedule.append({
                'day': 'Friday',
                'focus': 'Positional Study',
                'time': '15 minutes',
                'activities': ['Position Trainer', 'Master games']
            })
        
        # Weekend - Game analysis
        weekly_schedule.extend([
            {
                'day': 'Saturday',
                'focus': 'Game Analysis',
                'time': '30 minutes',
                'activities': ['Analyze your games', 'Identify mistakes']
            },
            {
                'day': 'Sunday',
                'focus': 'Review and Planning',
                'time': '15 minutes',
                'activities': ['Review week progress', 'Plan next week']
            }
        ])
        
        # Generate goals
        weekly_goals = [
            f"Complete {len(weekly_schedule)} study sessions",
            "Solve 20+ tactical puzzles",
            "Analyze 2-3 of your recent games"
        ]
        
        monthly_goals = [
            "Complete 4 weeks of structured study",
            "Solve 100+ tactical puzzles",
            "Analyze 10+ games for patterns",
            "Track improvement in identified weaknesses"
        ]
        
        return {
            'total_recommendations': len(recommendations),
            'study_schedule': weekly_schedule,
            'weekly_goals': weekly_goals,
            'monthly_goals': monthly_goals,
            'estimated_time_per_week': f"{len(weekly_schedule) * 15} minutes"
        }
    
    def export_recommendations(self, recommendations: List[Dict[str, Any]], filename: str = "chess_recommendations.json"):
        """Export recommendations to a JSON file."""
        export_data = {
            'recommendations': recommendations,
            'generated_at': str(datetime.now()),
            'total_recommendations': len(recommendations)
        }
        
        with open(filename, 'w') as f:
            json.dump(export_data, f, indent=2)
        
        print(f"Recommendations exported to {filename}")