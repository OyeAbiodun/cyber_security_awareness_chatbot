from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional
import os
import logging
from pathlib import Path
from datetime import datetime, timezone, timedelta

from database import get_db, init_db, User, ChatSession, Message, QuizAttempt, LearningProgress
from auth import get_password_hash, verify_password, create_access_token, get_current_user
from nlp_engine import nlp_engine
from quiz_data import get_quiz, get_all_topics

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

app = FastAPI(title="CyberWise - Cybersecurity Awareness Chatbot")
api_router = APIRouter(prefix="/api")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

init_db()

class UserRegister(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=6)

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    user: dict

class ChatMessage(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str
    intent: str
    confidence: float

class QuizStart(BaseModel):
    topic: str

class QuizAnswer(BaseModel):
    topic: str
    question_id: int
    answer: int

class QuizResult(BaseModel):
    correct: bool
    explanation: str
    next_question: Optional[dict] = None
    quiz_complete: bool = False
    final_score: Optional[dict] = None

@api_router.post("/auth/register", response_model=Token)
async def register(user_data: UserRegister, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(
        (User.username == user_data.username) | (User.email == user_data.email)
    ).first()
    
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username or email already registered"
        )
    
    user = User(
        username=user_data.username,
        email=user_data.email,
        password_hash=get_password_hash(user_data.password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    access_token = create_access_token(data={"sub": user.id})
    
    logger.info(f"New user registered: {user.username}")
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email
        }
    }

@api_router.post("/auth/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form_data.username).first()
    
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(data={"sub": user.id})
    
    logger.info(f"User logged in: {user.username}")
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email
        }
    }

@api_router.get("/auth/me")
async def get_me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "created_at": current_user.created_at.isoformat()
    }

@api_router.post("/chat", response_model=ChatResponse)
async def chat(
    chat_msg: ChatMessage,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    session = db.query(ChatSession).filter(
        ChatSession.user_id == current_user.id
    ).order_by(ChatSession.last_active.desc()).first()
    
    if not session or (datetime.now(timezone.utc) - session.last_active.replace(tzinfo=timezone.utc)) > timedelta(hours=1):
        session = ChatSession(user_id=current_user.id)
        db.add(session)
        db.commit()
        db.refresh(session)
    
    user_message = Message(
        session_id=session.id,
        sender_type="user",
        content=chat_msg.message
    )
    db.add(user_message)
    
    intent, confidence = nlp_engine.predict_intent(chat_msg.message)
    response_text = nlp_engine.generate_response(intent)
    
    bot_message = Message(
        session_id=session.id,
        sender_type="bot",
        content=response_text,
        intent=intent,
        confidence=confidence
    )
    db.add(bot_message)
    
    session.last_active = datetime.now(timezone.utc)
    
    if intent in ["ask_phishing", "ask_password", "ask_downloads", "ask_social_engineering"]:
        topic_map = {
            "ask_phishing": "phishing",
            "ask_password": "password",
            "ask_downloads": "downloads",
            "ask_social_engineering": "social_engineering"
        }
        topic = topic_map[intent]
        
        progress = db.query(LearningProgress).filter(
            LearningProgress.user_id == current_user.id,
            LearningProgress.topic == topic
        ).first()
        
        if not progress:
            progress = LearningProgress(
                user_id=current_user.id,
                topic=topic
            )
            db.add(progress)
        else:
            progress.last_accessed = datetime.now(timezone.utc)
    
    db.commit()
    
    logger.info(f"Chat - User: {current_user.username}, Intent: {intent}, Confidence: {confidence:.2f}")
    
    return {
        "response": response_text,
        "intent": intent,
        "confidence": confidence
    }

@api_router.get("/chat/history")
async def get_chat_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    session = db.query(ChatSession).filter(
        ChatSession.user_id == current_user.id
    ).order_by(ChatSession.last_active.desc()).first()
    
    if not session:
        return {"messages": []}
    
    messages = db.query(Message).filter(
        Message.session_id == session.id
    ).order_by(Message.created_at.asc()).all()
    
    return {
        "messages": [
            {
                "id": msg.id,
                "sender_type": msg.sender_type,
                "content": msg.content,
                "intent": msg.intent,
                "created_at": msg.created_at.isoformat()
            }
            for msg in messages
        ]
    }

@api_router.post("/quiz/start")
async def start_quiz(
    quiz_start: QuizStart,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    quiz = get_quiz(quiz_start.topic)
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz topic not found"
        )
    
    return {
        "topic": quiz_start.topic,
        "title": quiz["title"],
        "description": quiz["description"],
        "total_questions": len(quiz["questions"]),
        "first_question": {
            "id": quiz["questions"][0]["id"],
            "question": quiz["questions"][0]["question"],
            "options": quiz["questions"][0]["options"]
        }
    }

@api_router.post("/quiz/answer", response_model=QuizResult)
async def submit_answer(
    quiz_answer: QuizAnswer,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    quiz = get_quiz(quiz_answer.topic)
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz topic not found"
        )
    
    question = next(
        (q for q in quiz["questions"] if q["id"] == quiz_answer.question_id),
        None
    )
    
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    
    is_correct = quiz_answer.answer == question["correct"]
    
    current_index = next(
        i for i, q in enumerate(quiz["questions"]) if q["id"] == quiz_answer.question_id
    )
    
    result = {
        "correct": is_correct,
        "explanation": question["explanation"],
        "quiz_complete": False
    }
    
    if current_index + 1 < len(quiz["questions"]):
        next_q = quiz["questions"][current_index + 1]
        result["next_question"] = {
            "id": next_q["id"],
            "question": next_q["question"],
            "options": next_q["options"]
        }
    else:
        result["quiz_complete"] = True
    
    return result

@api_router.post("/quiz/complete")
async def complete_quiz(
    topic: str,
    score: int,
    total: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    quiz_attempt = QuizAttempt(
        user_id=current_user.id,
        topic=topic,
        score=score,
        total_questions=total
    )
    db.add(quiz_attempt)
    
    progress = db.query(LearningProgress).filter(
        LearningProgress.user_id == current_user.id,
        LearningProgress.topic == topic
    ).first()
    
    if not progress:
        progress = LearningProgress(
            user_id=current_user.id,
            topic=topic,
            completed=True
        )
        db.add(progress)
    else:
        progress.completed = True
        progress.last_accessed = datetime.now(timezone.utc)
    
    db.commit()
    
    logger.info(f"Quiz completed - User: {current_user.username}, Topic: {topic}, Score: {score}/{total}")
    
    return {
        "message": "Quiz completed successfully",
        "score": score,
        "total": total,
        "percentage": round((score / total) * 100, 1)
    }

@api_router.get("/topics")
async def get_topics():
    topics = {
        "phishing": {
            "id": "phishing",
            "title": "Phishing Awareness",
            "description": "Learn to identify and avoid phishing emails and attacks",
            "icon": "Fish",
            "color": "from-red-500 to-orange-500"
        },
        "password": {
            "id": "password",
            "title": "Password Hygiene",
            "description": "Master best practices for creating and managing strong passwords",
            "icon": "Lock",
            "color": "from-blue-500 to-cyan-500"
        },
        "downloads": {
            "id": "downloads",
            "title": "Safe Download Practices",
            "description": "Understand how to safely download and manage files",
            "icon": "Download",
            "color": "from-green-500 to-emerald-500"
        },
        "social_engineering": {
            "id": "social_engineering",
            "title": "Social Engineering Defense",
            "description": "Recognize and defend against social engineering tactics",
            "icon": "Users",
            "color": "from-purple-500 to-pink-500"
        }
    }
    return {"topics": list(topics.values())}

@api_router.get("/user/progress")
async def get_user_progress(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    progress = db.query(LearningProgress).filter(
        LearningProgress.user_id == current_user.id
    ).all()
    
    quiz_attempts = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id
    ).order_by(QuizAttempt.completed_at.desc()).all()
    
    return {
        "learning_progress": [
            {
                "topic": p.topic,
                "completed": p.completed,
                "last_accessed": p.last_accessed.isoformat()
            }
            for p in progress
        ],
        "quiz_attempts": [
            {
                "topic": qa.topic,
                "score": qa.score,
                "total_questions": qa.total_questions,
                "percentage": round((qa.score / qa.total_questions) * 100, 1),
                "completed_at": qa.completed_at.isoformat()
            }
            for qa in quiz_attempts
        ]
    }

@api_router.get("/user/stats")
async def get_user_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    total_messages = db.query(Message).join(ChatSession).filter(
        ChatSession.user_id == current_user.id
    ).count()
    
    quiz_attempts = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id
    ).all()
    
    total_quizzes = len(quiz_attempts)
    
    if quiz_attempts:
        avg_score = sum(qa.score / qa.total_questions for qa in quiz_attempts) / len(quiz_attempts) * 100
    else:
        avg_score = 0
    
    completed_topics = db.query(LearningProgress).filter(
        LearningProgress.user_id == current_user.id,
        LearningProgress.completed == True
    ).count()
    
    return {
        "total_messages": total_messages,
        "total_quizzes": total_quizzes,
        "average_score": round(avg_score, 1),
        "completed_topics": completed_topics,
        "total_topics": 4
    }

app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

@app.get("/")
async def root():
    return {"message": "CyberWise API - Cybersecurity Awareness Chatbot"}
