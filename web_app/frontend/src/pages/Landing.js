import React from 'react';
import { Link } from 'react-router-dom';
import { ShieldCheck, MessageSquare, BookOpen, Trophy, ArrowRight, CheckCircle } from 'lucide-react';
import { Button } from '../components/ui/button';
import { Card } from '../components/ui/card';

export const Landing = () => {
  const features = [
    {
      icon: MessageSquare,
      title: 'Interactive Chat Learning',
      description: 'Learn cybersecurity concepts through natural conversations with our AI assistant',
    },
    {
      icon: BookOpen,
      title: 'Comprehensive Modules',
      description: 'Cover essential topics: phishing, passwords, downloads, and social engineering',
    },
    {
      icon: Trophy,
      title: 'Knowledge Assessment',
      description: 'Test your understanding with interactive quizzes and track your progress',
    },
  ];

  const topics = [
    'Identify phishing emails',
    'Create strong passwords',
    'Download files safely',
    'Defend against social engineering',
  ];

  return (
    <div className="min-h-screen bg-background">
      {/* Hero Section */}
      <section className="relative overflow-hidden gradient-hero">
        <div className="max-w-7xl mx-auto px-6 md:px-12 lg:px-20 py-20 md:py-32">
          <div className="grid lg:grid-cols-2 gap-12 items-center">
            <div className="space-y-8 animate-fade-in">
              <div className="inline-flex items-center gap-2 bg-primary/10 text-primary px-4 py-2 rounded-full">
                <ShieldCheck className="w-4 h-4" />
                <span className="font-mono text-xs uppercase tracking-wider">BSc Final Year Project</span>
              </div>

              <h1 className="text-4xl sm:text-5xl lg:text-6xl font-heading font-bold text-balance leading-tight">
                Master Cybersecurity
                <span className="block text-primary mt-2">One Chat at a Time</span>
              </h1>

              <p className="text-lg md:text-xl text-muted-foreground leading-relaxed max-w-xl">
                An interactive chatbot designed to boost your cybersecurity awareness through engaging conversations, practical scenarios, and knowledge assessments.
              </p>

              <div className="flex flex-col sm:flex-row gap-4">
                <Link to="/register" data-testid="get-started-btn">
                  <Button className="btn-primary w-full sm:w-auto">
                    Get Started
                    <ArrowRight className="ml-2 w-5 h-5" />
                  </Button>
                </Link>
                <Link to="/login" data-testid="login-link-hero">
                  <Button className="btn-secondary w-full sm:w-auto">
                    Already have an account?
                  </Button>
                </Link>
              </div>
            </div>

            <div className="relative animate-slide-up hidden lg:block">
              <img
                src="https://images.pexels.com/photos/7973210/pexels-photo-7973210.jpeg"
                alt="Students learning together"
                className="rounded-3xl shadow-2xl w-full h-[500px] object-cover"
              />
              <div className="absolute -bottom-6 -left-6 bg-white p-6 rounded-2xl shadow-xl">
                <div className="flex items-center gap-3">
                  <div className="w-12 h-12 bg-accent/10 rounded-full flex items-center justify-center">
                    <CheckCircle className="w-6 h-6 text-accent" />
                  </div>
                  <div>
                    <div className="font-heading font-bold text-2xl">100+</div>
                    <div className="text-sm text-muted-foreground">Security Tips</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 md:py-32 bg-white">
        <div className="max-w-7xl mx-auto px-6 md:px-12 lg:px-20">
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl lg:text-5xl font-heading font-bold mb-4">
              Learn Security, Your Way
            </h2>
            <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
              Designed for students and professionals looking to strengthen their cybersecurity knowledge
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-8">
            {features.map((feature, idx) => {
              const Icon = feature.icon;
              return (
                <Card
                  key={idx}
                  className="p-8 card-hover border-none shadow-lg"
                  data-testid={`feature-card-${idx}`}
                >
                  <div className="w-14 h-14 bg-primary/10 rounded-2xl flex items-center justify-center mb-6">
                    <Icon className="w-7 h-7 text-primary" />
                  </div>
                  <h3 className="text-xl font-heading font-bold mb-3">{feature.title}</h3>
                  <p className="text-muted-foreground leading-relaxed">{feature.description}</p>
                </Card>
              );
            })}
          </div>
        </div>
      </section>

      {/* Topics Section */}
      <section className="py-20 md:py-32">
        <div className="max-w-7xl mx-auto px-6 md:px-12 lg:px-20">
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl lg:text-5xl font-heading font-bold mb-4">
              What You'll Learn
            </h2>
            <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
              Essential cybersecurity skills for the modern digital world
            </p>
          </div>

          <div className="grid sm:grid-cols-2 gap-6 max-w-3xl mx-auto">
            {topics.map((topic, idx) => (
              <div
                key={idx}
                className="flex items-center gap-4 bg-white p-6 rounded-xl shadow-md hover:shadow-lg transition-shadow"
                data-testid={`topic-item-${idx}`}
              >
                <div className="w-10 h-10 bg-accent/10 rounded-full flex items-center justify-center flex-shrink-0">
                  <CheckCircle className="w-6 h-6 text-accent" />
                </div>
                <span className="font-medium text-lg">{topic}</span>
              </div>
            ))}
          </div>

          <div className="text-center mt-12">
            <Link to="/register" data-testid="cta-start-learning">
              <Button className="btn-primary">
                Start Learning Today
                <ArrowRight className="ml-2 w-5 h-5" />
              </Button>
            </Link>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-white border-t border-muted py-12">
        <div className="max-w-7xl mx-auto px-6 md:px-12 lg:px-20">
          <div className="flex flex-col md:flex-row items-center justify-between gap-4">
            <div className="flex items-center gap-2">
              <ShieldCheck className="w-6 h-6 text-primary" />
              <span className="font-heading font-bold text-lg">CyberWise</span>
            </div>
            <p className="text-muted-foreground text-sm text-center">
              © 2024 CyberWise - BSc Final Year Project | Cybersecurity Awareness Training
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
};
