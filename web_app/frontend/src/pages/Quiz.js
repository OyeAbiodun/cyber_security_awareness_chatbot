import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import axios from 'axios';
import { Navbar } from '../components/Navbar';
import { Card } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Progress } from '../components/ui/progress';
import { CheckCircle, XCircle, Trophy, ArrowRight } from 'lucide-react';
import { toast } from 'sonner';

const API_URL = process.env.REACT_APP_BACKEND_URL + '/api';

export const Quiz = () => {
  const { topic } = useParams();
  const navigate = useNavigate();
  const [quizData, setQuizData] = useState(null);
  const [currentQuestion, setCurrentQuestion] = useState(null);
  const [selectedAnswer, setSelectedAnswer] = useState(null);
  const [showExplanation, setShowExplanation] = useState(false);
  const [isCorrect, setIsCorrect] = useState(false);
  const [explanation, setExplanation] = useState('');
  const [score, setScore] = useState(0);
  const [questionNumber, setQuestionNumber] = useState(1);
  const [loading, setLoading] = useState(true);
  const [quizComplete, setQuizComplete] = useState(false);

  useEffect(() => {
    startQuiz();
  }, [topic]);

  const startQuiz = async () => {
    try {
      const response = await axios.post(`${API_URL}/quiz/start`, { topic });
      setQuizData(response.data);
      setCurrentQuestion(response.data.first_question);
      setQuestionNumber(1);
    } catch (error) {
      console.error('Failed to start quiz:', error);
      toast.error('Failed to load quiz. Please try again.');
      navigate('/modules');
    } finally {
      setLoading(false);
    }
  };

  const submitAnswer = async () => {
    if (selectedAnswer === null) {
      toast.error('Please select an answer');
      return;
    }

    try {
      const response = await axios.post(`${API_URL}/quiz/answer`, {
        topic,
        question_id: currentQuestion.id,
        answer: selectedAnswer,
      });

      setIsCorrect(response.data.correct);
      setExplanation(response.data.explanation);
      setShowExplanation(true);

      if (response.data.correct) {
        setScore(score + 1);
      }

      if (response.data.quiz_complete) {
        await completeQuiz();
      }
    } catch (error) {
      console.error('Failed to submit answer:', error);
      toast.error('Failed to submit answer. Please try again.');
    }
  };

  const completeQuiz = async () => {
    try {
      await axios.post(`${API_URL}/quiz/complete?topic=${topic}&score=${score + (isCorrect ? 1 : 0)}&total=${quizData.total_questions}`);
      setQuizComplete(true);
    } catch (error) {
      console.error('Failed to complete quiz:', error);
    }
  };

  const nextQuestion = async () => {
    try {
      const response = await axios.post(`${API_URL}/quiz/answer`, {
        topic,
        question_id: currentQuestion.id,
        answer: selectedAnswer,
      });

      if (response.data.next_question) {
        setCurrentQuestion(response.data.next_question);
        setSelectedAnswer(null);
        setShowExplanation(false);
        setQuestionNumber(questionNumber + 1);
      }
    } catch (error) {
      console.error('Failed to get next question:', error);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-background">
        <Navbar />
        <div className="flex items-center justify-center h-[calc(100vh-64px)]">
          <div className="text-center">
            <div className="w-16 h-16 border-4 border-primary border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
            <p className="text-muted-foreground">Loading quiz...</p>
          </div>
        </div>
      </div>
    );
  }

  if (quizComplete) {
    const finalScore = score + (isCorrect ? 1 : 0);
    const percentage = ((finalScore / quizData.total_questions) * 100).toFixed(0);

    return (
      <div className="min-h-screen bg-background">
        <Navbar />
        <div className="max-w-3xl mx-auto px-6 py-12">
          <Card className="p-12 border-none shadow-2xl text-center" data-testid="quiz-complete-card">
            <div className="w-24 h-24 bg-primary/10 rounded-full flex items-center justify-center mx-auto mb-6">
              <Trophy className="w-12 h-12 text-primary" />
            </div>
            <h1 className="text-3xl md:text-4xl font-heading font-bold mb-4">
              Quiz Complete! 🎉
            </h1>
            <p className="text-lg text-muted-foreground mb-8">
              Great job completing the {quizData.title}
            </p>

            <div className="bg-gradient-to-br from-primary/5 to-accent/5 rounded-2xl p-8 mb-8">
              <div className="text-6xl font-heading font-bold text-primary mb-2">
                {percentage}%
              </div>
              <div className="text-lg text-muted-foreground">
                {finalScore} out of {quizData.total_questions} correct
              </div>
            </div>

            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Button
                onClick={() => navigate('/modules')}
                className="btn-secondary"
                data-testid="back-to-modules-btn"
              >
                Back to Modules
              </Button>
              <Button
                onClick={() => window.location.reload()}
                className="btn-primary"
                data-testid="retake-quiz-btn"
              >
                Retake Quiz
              </Button>
            </div>
          </Card>
        </div>
      </div>
    );
  }

  if (!currentQuestion) {
    return null;
  }

  const progress = ((questionNumber - 1) / quizData.total_questions) * 100;

  return (
    <div className="min-h-screen bg-background">
      <Navbar />

      <div className="max-w-4xl mx-auto px-6 py-12">
        {/* Progress Header */}
        <div className="mb-8">
          <div className="flex items-center justify-between mb-3">
            <span className="text-sm font-medium text-muted-foreground">
              Question {questionNumber} of {quizData.total_questions}
            </span>
            <span className="text-sm font-bold text-primary">
              Score: {score}/{quizData.total_questions}
            </span>
          </div>
          <Progress value={progress} className="h-2" />
        </div>

        {/* Question Card */}
        <Card className="p-8 md:p-12 border-none shadow-xl mb-6" data-testid="question-card">
          <h2 className="text-2xl md:text-3xl font-heading font-bold mb-8 leading-tight">
            {currentQuestion.question}
          </h2>

          <div className="space-y-4">
            {currentQuestion.options.map((option, idx) => (
              <button
                key={idx}
                onClick={() => !showExplanation && setSelectedAnswer(idx)}
                disabled={showExplanation}
                className={`w-full text-left p-6 rounded-xl border-2 transition-all ${
                  selectedAnswer === idx
                    ? 'border-primary bg-primary/5'
                    : 'border-muted hover:border-primary/50 hover:bg-muted/30'
                } ${showExplanation ? 'cursor-not-allowed opacity-60' : 'cursor-pointer'}`}
                data-testid={`option-${idx}`}
              >
                <div className="flex items-center gap-4">
                  <div
                    className={`w-10 h-10 rounded-full border-2 flex items-center justify-center font-bold ${
                      selectedAnswer === idx
                        ? 'border-primary bg-primary text-white'
                        : 'border-muted-foreground/30 text-muted-foreground'
                    }`}
                  >
                    {String.fromCharCode(65 + idx)}
                  </div>
                  <span className="flex-1 font-medium">{option}</span>
                </div>
              </button>
            ))}
          </div>

          {showExplanation && (
            <div
              className={`mt-8 p-6 rounded-xl ${
                isCorrect ? 'bg-accent/10 border-2 border-accent' : 'bg-destructive/10 border-2 border-destructive'
              }`}
              data-testid="explanation-section"
            >
              <div className="flex items-start gap-3 mb-3">
                {isCorrect ? (
                  <CheckCircle className="w-6 h-6 text-accent flex-shrink-0 mt-1" />
                ) : (
                  <XCircle className="w-6 h-6 text-destructive flex-shrink-0 mt-1" />
                )}
                <div>
                  <div className="font-heading font-bold text-lg mb-2">
                    {isCorrect ? 'Correct!' : 'Not quite right'}
                  </div>
                  <p className="text-sm leading-relaxed">{explanation}</p>
                </div>
              </div>
            </div>
          )}

          <div className="mt-8">
            {!showExplanation ? (
              <Button
                onClick={submitAnswer}
                className="btn-primary w-full md:w-auto"
                disabled={selectedAnswer === null}
                data-testid="submit-answer-btn"
              >
                Submit Answer
              </Button>
            ) : !quizComplete ? (
              <Button
                onClick={nextQuestion}
                className="btn-primary w-full md:w-auto"
                data-testid="next-question-btn"
              >
                Next Question
                <ArrowRight className="ml-2 w-5 h-5" />
              </Button>
            ) : null}
          </div>
        </Card>
      </div>
    </div>
  );
};
