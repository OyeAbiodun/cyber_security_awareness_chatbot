import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import { Navbar } from '../components/Navbar';
import { Card } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Fish, Lock, Download, Users, ArrowRight } from 'lucide-react';

const API_URL = process.env.REACT_APP_BACKEND_URL + '/api';

const iconMap = {
  Fish: Fish,
  Lock: Lock,
  Download: Download,
  Users: Users,
};

export const Modules = () => {
  const [topics, setTopics] = useState([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    fetchTopics();
  }, []);

  const fetchTopics = async () => {
    try {
      const response = await axios.get(`${API_URL}/topics`);
      setTopics(response.data.topics || []);
    } catch (error) {
      console.error('Failed to fetch topics:', error);
    } finally {
      setLoading(false);
    }
  };

  const startQuiz = (topicId) => {
    navigate(`/quiz/${topicId}`);
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-background">
        <Navbar />
        <div className="flex items-center justify-center h-[calc(100vh-64px)]">
          <div className="text-center">
            <div className="w-16 h-16 border-4 border-primary border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
            <p className="text-muted-foreground">Loading modules...</p>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-background">
      <Navbar />

      <div className="max-w-7xl mx-auto px-6 md:px-12 lg:px-20 py-12">
        {/* Header */}
        <div className="mb-12">
          <h1 className="text-3xl md:text-4xl font-heading font-bold mb-2">
            Learning Modules
          </h1>
          <p className="text-muted-foreground text-lg">
            Master essential cybersecurity topics through interactive quizzes
          </p>
        </div>

        {/* Topics Grid */}
        <div className="grid md:grid-cols-2 gap-8">
          {topics.map((topic, idx) => {
            const Icon = iconMap[topic.icon] || Fish;
            return (
              <Card
                key={topic.id}
                className="p-8 border-none shadow-lg card-hover group"
                data-testid={`module-card-${idx}`}
              >
                <div className="flex items-start justify-between mb-6">
                  <div className={`w-16 h-16 bg-gradient-to-br ${topic.color} rounded-2xl flex items-center justify-center`}>
                    <Icon className="w-8 h-8 text-white" />
                  </div>
                </div>

                <h2 className="text-2xl font-heading font-bold mb-3">{topic.title}</h2>
                <p className="text-muted-foreground mb-6 leading-relaxed">
                  {topic.description}
                </p>

                <Button
                  onClick={() => startQuiz(topic.id)}
                  className="btn-primary w-full group-hover:shadow-xl transition-shadow"
                  data-testid={`start-quiz-btn-${idx}`}
                >
                  Start Quiz
                  <ArrowRight className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform" />
                </Button>
              </Card>
            );
          })}
        </div>

        {/* Info Card */}
        <Card className="mt-12 p-8 border-none shadow-lg bg-gradient-to-br from-primary/5 to-accent/5">
          <div className="text-center max-w-2xl mx-auto">
            <h3 className="text-xl font-heading font-bold mb-3">
              💡 How to Get the Most Out of Your Learning
            </h3>
            <p className="text-muted-foreground">
              Each module includes interactive quizzes to test your knowledge. Take your time, read
              the explanations, and don't hesitate to retake quizzes to improve your score. You can
              also chat with our AI assistant to learn more about any topic!
            </p>
          </div>
        </Card>
      </div>
    </div>
  );
};
