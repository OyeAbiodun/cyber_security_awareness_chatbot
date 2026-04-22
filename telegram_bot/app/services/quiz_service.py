import json
import random
from typing import Dict, List, Optional
from app.config import config
import logging

logger = logging.getLogger(__name__)

class QuizService:
    """Service for managing quizzes"""
    
    def __init__(self):
        self.quizzes: Dict = {}
        self.load_quizzes()
    
    def load_quizzes(self):
        """Load quiz data from JSON file"""
        try:
            with open(config.QUIZ_DATA_FILE, 'r', encoding='utf-8') as f:
                self.quizzes = json.load(f)
            total_questions = sum(len(q['questions']) for q in self.quizzes.values())
            logger.info(f"Loaded {len(self.quizzes)} quizzes with {total_questions} total questions")
        except Exception as e:
            logger.error(f"Error loading quiz data: {e}")
            self.quizzes = {}
    
    def get_quiz(self, topic: str) -> Optional[Dict]:
        """Get quiz data for given topic"""
        return self.quizzes.get(topic)
    
    def get_all_topics(self) -> List[str]:
        """Get list of all quiz topics"""
        return list(self.quizzes.keys())
    
    def get_topic_info(self, topic: str) -> Dict:
        """Get topic metadata"""
        quiz = self.get_quiz(topic)
        if quiz:
            return {
                'title': quiz.get('title', ''),
                'description': quiz.get('description', ''),
                'icon': quiz.get('icon', '📝'),
                'total_questions': len(quiz.get('questions', []))
            }
        return {}
    
    def get_question(self, topic: str, question_id: int) -> Optional[Dict]:
        """Get specific question by ID"""
        quiz = self.get_quiz(topic)
        if not quiz:
            return None
        
        questions = quiz.get('questions', [])
        for q in questions:
            if q.get('id') == question_id:
                return q
        return None
    
    def get_first_question(self, topic: str) -> Optional[Dict]:
        """Get first question of a quiz"""
        quiz = self.get_quiz(topic)
        if not quiz:
            return None
        
        questions = quiz.get('questions', [])
        return questions[0] if questions else None
    
    def get_next_question(self, topic: str, current_question_id: int) -> Optional[Dict]:
        """Get next question after current one"""
        quiz = self.get_quiz(topic)
        if not quiz:
            return None
        
        questions = quiz.get('questions', [])
        current_index = None
        
        for i, q in enumerate(questions):
            if q.get('id') == current_question_id:
                current_index = i
                break
        
        if current_index is not None and current_index + 1 < len(questions):
            return questions[current_index + 1]
        
        return None
    
    def check_answer(self, topic: str, question_id: int, answer_index: int) -> Dict:
        """
        Check if answer is correct
        Returns: {'correct': bool, 'explanation': str}
        """
        question = self.get_question(topic, question_id)
        if not question:
            return {'correct': False, 'explanation': 'Question not found'}
        
        correct_answer = question.get('correct_answer')
        is_correct = answer_index == correct_answer
        
        return {
            'correct': is_correct,
            'explanation': question.get('explanation', ''),
            'correct_answer': correct_answer
        }
    
    def format_question(self, question: Dict, question_number: int, total: int) -> str:
        """Format question for display"""
        text = f"*Question {question_number}/{total}*\n\n"
        text += f"{question.get('question', '')}\n"
        return text
    
    def get_quiz_summary(self, topic: str, score: int, total: int) -> str:
        """Get formatted quiz summary"""
        quiz = self.get_quiz(topic)
        percentage = (score / total * 100) if total > 0 else 0
        
        emoji = "🏆" if percentage >= 80 else "👍" if percentage >= 60 else "📚"
        
        summary = f"{emoji} *Quiz Complete!*\n\n"
        summary += f"*{quiz.get('title', 'Quiz')}*\n\n"
        summary += f"*Final Score: {score}/{total} ({percentage:.0f}%)*\n\n"
        
        if percentage >= 80:
            summary += "Excellent work! You have a strong understanding of this topic. 🎉"
        elif percentage >= 60:
            summary += "Good effort! Review the material and try again to improve. 💪"
        else:
            summary += "Keep learning! Review the content and retake the quiz. 📖"
        
        summary += "\n\nType /quiz to try another topic!"
        
        return summary

# Global instance
quiz_service = QuizService()
