import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import axios from 'axios';
import { Navbar } from '../components/Navbar';
import { Card } from '../components/ui/card';
import { Progress } from '../components/ui/progress';
import { MessageSquare, Trophy, Target, TrendingUp, Clock, Award } from 'lucide-react';
import { Button } from '../components/ui/button';

const API_URL = process.env.REACT_APP_BACKEND_URL + '/api';

export const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [progress, setProgress] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const [statsRes, progressRes] = await Promise.all([
        axios.get(`${API_URL}/user/stats`),
        axios.get(`${API_URL}/user/progress`),
      ]);

      setStats(statsRes.data);
      setProgress(progressRes.data);
    } catch (error) {
      console.error('Failed to fetch dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-background">
        <Navbar />
        <div className="flex items-center justify-center h-[calc(100vh-64px)]">
          <div className="text-center">
            <div className="w-16 h-16 border-4 border-primary border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
            <p className="text-muted-foreground">Loading your dashboard...</p>
          </div>
        </div>
      </div>
    );
  }

  const completionPercentage = stats
    ? (stats.completed_topics / stats.total_topics) * 100
    : 0;

  return (
    <div className="min-h-screen bg-background">
      <Navbar />

      <div className="max-w-7xl mx-auto px-6 md:px-12 lg:px-20 py-12">
        {/* Welcome Section */}
        <div className="mb-12">
          <h1 className="text-3xl md:text-4xl font-heading font-bold mb-2">
            Welcome Back! 👋
          </h1>
          <p className="text-muted-foreground text-lg">
            Here's your cybersecurity learning progress
          </p>
        </div>

        {/* Stats Grid */}
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
          <Card className="p-6 border-none shadow-md" data-testid="stat-messages">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-primary/10 rounded-2xl flex items-center justify-center">
                <MessageSquare className="w-6 h-6 text-primary" />
              </div>
              <TrendingUp className="w-5 h-5 text-accent" />
            </div>
            <div className="text-3xl font-heading font-bold mb-1">
              {stats?.total_messages || 0}
            </div>
            <div className="text-sm text-muted-foreground">Chat Messages</div>
          </Card>

          <Card className="p-6 border-none shadow-md" data-testid="stat-quizzes">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-secondary/20 rounded-2xl flex items-center justify-center">
                <Trophy className="w-6 h-6 text-secondary-foreground" />
              </div>
            </div>
            <div className="text-3xl font-heading font-bold mb-1">
              {stats?.total_quizzes || 0}
            </div>
            <div className="text-sm text-muted-foreground">Quizzes Completed</div>
          </Card>

          <Card className="p-6 border-none shadow-md" data-testid="stat-score">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-accent/10 rounded-2xl flex items-center justify-center">
                <Award className="w-6 h-6 text-accent" />
              </div>
            </div>
            <div className="text-3xl font-heading font-bold mb-1">
              {stats?.average_score?.toFixed(0) || 0}%
            </div>
            <div className="text-sm text-muted-foreground">Average Score</div>
          </Card>

          <Card className="p-6 border-none shadow-md" data-testid="stat-topics">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-primary/10 rounded-2xl flex items-center justify-center">
                <Target className="w-6 h-6 text-primary" />
              </div>
            </div>
            <div className="text-3xl font-heading font-bold mb-1">
              {stats?.completed_topics || 0}/{stats?.total_topics || 4}
            </div>
            <div className="text-sm text-muted-foreground">Topics Completed</div>
          </Card>
        </div>

        {/* Progress Overview */}
        <div className="grid lg:grid-cols-2 gap-8 mb-12">
          <Card className="p-8 border-none shadow-lg" data-testid="overall-progress-card">
            <h2 className="text-xl font-heading font-bold mb-6">Overall Progress</h2>
            <div className="space-y-4">
              <div className="flex items-center justify-between mb-2">
                <span className="text-sm font-medium">Course Completion</span>
                <span className="text-sm font-bold text-primary">
                  {completionPercentage.toFixed(0)}%
                </span>
              </div>
              <Progress value={completionPercentage} className="h-3" />
              <p className="text-sm text-muted-foreground">
                Keep going! Complete all modules to master cybersecurity basics.
              </p>
            </div>

            <div className="mt-8">
              <Link to="/modules" data-testid="continue-learning-btn">
                <Button className="btn-primary w-full">
                  Continue Learning
                </Button>
              </Link>
            </div>
          </Card>

          <Card className="p-8 border-none shadow-lg" data-testid="recent-activity-card">
            <h2 className="text-xl font-heading font-bold mb-6">Recent Quiz Results</h2>
            {progress?.quiz_attempts && progress.quiz_attempts.length > 0 ? (
              <div className="space-y-4">
                {progress.quiz_attempts.slice(0, 4).map((attempt, idx) => (
                  <div
                    key={idx}
                    className="flex items-center justify-between p-4 bg-muted/30 rounded-xl"
                    data-testid={`quiz-attempt-${idx}`}
                  >
                    <div className="flex items-center gap-3">
                      <div className="w-10 h-10 bg-primary/10 rounded-full flex items-center justify-center">
                        <Trophy className="w-5 h-5 text-primary" />
                      </div>
                      <div>
                        <div className="font-medium capitalize">
                          {attempt.topic.replace('_', ' ')}
                        </div>
                        <div className="text-xs text-muted-foreground flex items-center gap-1">
                          <Clock className="w-3 h-3" />
                          {new Date(attempt.completed_at).toLocaleDateString()}
                        </div>
                      </div>
                    </div>
                    <div className="text-right">
                      <div className="font-bold text-lg">{attempt.percentage}%</div>
                      <div className="text-xs text-muted-foreground">
                        {attempt.score}/{attempt.total_questions}
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <div className="text-center py-8">
                <Trophy className="w-12 h-12 text-muted-foreground/50 mx-auto mb-3" />
                <p className="text-muted-foreground mb-4">No quizzes completed yet</p>
                <Link to="/modules" data-testid="take-first-quiz-btn">
                  <Button className="btn-secondary">Take Your First Quiz</Button>
                </Link>
              </div>
            )}
          </Card>
        </div>

        {/* Quick Actions */}
        <Card className="p-8 border-none shadow-lg bg-gradient-to-br from-primary/5 to-accent/5">
          <h2 className="text-xl font-heading font-bold mb-6">Quick Actions</h2>
          <div className="grid sm:grid-cols-2 gap-4">
            <Link to="/chat" data-testid="quick-action-chat">
              <div className="flex items-center gap-4 p-4 bg-white rounded-xl hover:shadow-md transition-shadow cursor-pointer">
                <div className="w-12 h-12 bg-primary/10 rounded-full flex items-center justify-center">
                  <MessageSquare className="w-6 h-6 text-primary" />
                </div>
                <div>
                  <div className="font-heading font-bold">Start Chatting</div>
                  <div className="text-sm text-muted-foreground">
                    Learn through conversation
                  </div>
                </div>
              </div>
            </Link>

            <Link to="/modules" data-testid="quick-action-modules">
              <div className="flex items-center gap-4 p-4 bg-white rounded-xl hover:shadow-md transition-shadow cursor-pointer">
                <div className="w-12 h-12 bg-accent/10 rounded-full flex items-center justify-center">
                  <Trophy className="w-6 h-6 text-accent" />
                </div>
                <div>
                  <div className="font-heading font-bold">Browse Modules</div>
                  <div className="text-sm text-muted-foreground">
                    Explore security topics
                  </div>
                </div>
              </div>
            </Link>
          </div>
        </Card>
      </div>
    </div>
  );
};
