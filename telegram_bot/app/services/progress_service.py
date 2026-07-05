from sqlalchemy.orm import Session
from datetime import datetime, timezone
from app.database.models import User, QuizAttempt, LearningProgress, Message, ChatSession
from app.services.quiz_service import quiz_service
from typing import Dict, Optional
import logging

logger = logging.getLogger(__name__)

class ProgressService:
    """Service for managing user progress and statistics"""
    
    def get_or_create_user(self, db: Session, telegram_id: int, username: str = None, first_name: str = None) -> User:
        """Get existing user or create new one"""
        user = db.query(User).filter(User.telegram_id == telegram_id).first()
        
        if not user:
            user = User(
                telegram_id=telegram_id,
                username=username,
                first_name=first_name
            )
            db.add(user)
            db.commit()
            db.refresh(user)
            logger.info(f"Created new user: {telegram_id}")
        
        return user
    
    def record_quiz_attempt(self, db: Session, user_id: int, topic: str, score: int, total: int):
        """Record a quiz attempt"""
        quiz_attempt = QuizAttempt(
            user_id=user_id,
            topic=topic,
            score=score,
            total_questions=total
        )
        db.add(quiz_attempt)
        
        # Update learning progress
        progress = db.query(LearningProgress).filter(
            LearningProgress.user_id == user_id,
            LearningProgress.topic == topic
        ).first()
        
        if not progress:
            progress = LearningProgress(
                user_id=user_id,
                topic=topic,
                completed=True
            )
            db.add(progress)
        else:
            progress.completed = True
            progress.last_accessed = datetime.now(timezone.utc)
        
        db.commit()
        logger.info(f"Recorded quiz: user={user_id}, topic={topic}, score={score}/{total}")
    
    def update_topic_progress(self, db: Session, user_id: int, topic: str):
        """Update that user accessed a topic"""
        progress = db.query(LearningProgress).filter(
            LearningProgress.user_id == user_id,
            LearningProgress.topic == topic
        ).first()
        
        if not progress:
            progress = LearningProgress(
                user_id=user_id,
                topic=topic,
                completed=False
            )
            db.add(progress)
        else:
            progress.last_accessed = datetime.now(timezone.utc)
        
        db.commit()
    
    def get_user_stats(self, db: Session, user_id: int) -> Dict:
        """Get user statistics"""
        # Total messages
        total_messages = db.query(Message).join(ChatSession).filter(
            ChatSession.user_id == user_id
        ).count()
        
        # Quiz attempts
        quiz_attempts = db.query(QuizAttempt).filter(
            QuizAttempt.user_id == user_id
        ).all()
        
        total_quizzes = len(quiz_attempts)
        
        # Average score
        if quiz_attempts:
            avg_score = sum(qa.score / qa.total_questions for qa in quiz_attempts) / len(quiz_attempts) * 100
        else:
            avg_score = 0
        
        # Completed topics
        completed_topics = db.query(LearningProgress).filter(
            LearningProgress.user_id == user_id,
            LearningProgress.completed == True
        ).count()
        
        return {
            'total_messages': total_messages,
            'total_quizzes': total_quizzes,
            'average_score': round(avg_score, 1),
            'completed_topics': completed_topics,
            'total_topics': len(quiz_service.get_all_topics())
        }
    
    def get_quiz_history(self, db: Session, user_id: int, limit: int = 5) -> list:
        """Get recent quiz attempts"""
        attempts = db.query(QuizAttempt).filter(
            QuizAttempt.user_id == user_id
        ).order_by(QuizAttempt.completed_at.desc()).limit(limit).all()
        
        return [
            {
                'topic': attempt.topic,
                'score': attempt.score,
                'total': attempt.total_questions,
                'percentage': round((attempt.score / attempt.total_questions) * 100, 1),
                'date': attempt.completed_at.strftime('%Y-%m-%d')
            }
            for attempt in attempts
        ]
    
    def format_progress_message(self, stats: Dict, quiz_history: list) -> str:
        """Format progress message for display"""
        msg = "*Your Learning Progress*\n\n"
        msg += "*Statistics:*\n"
        msg += f"- Text Messages: {stats['total_messages']}\n"
        msg += f"- Quizzes Completed: {stats['total_quizzes']}\n"
        msg += f"- Topics Completed: {stats['completed_topics']}/{stats['total_topics']}\n"
        
        if stats['total_quizzes'] > 0:
            msg += f"- Average Score: {stats['average_score']}%\n"
        
        if quiz_history:
            msg += "\n*Recent Quiz Results:*\n"
            for attempt in quiz_history[:3]:
                topic_name = attempt['topic'].replace('_', ' ').title()
                msg += f"- {topic_name}: {attempt['score']}/{attempt['total']} ({attempt['percentage']}%)\n"
        else:
            msg += "\nTake your first quiz with /quiz\n"
        
        msg += "\nKeep learning and stay secure."
        
        return msg

# Global instance
progress_service = ProgressService()
