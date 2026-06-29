import React from 'react';
import { Link } from 'react-router-dom';
import { ShieldCheck, MessageSquare, Trophy, TrendingUp, LogOut } from 'lucide-react';
import { useAuth } from '../contexts/AuthContext';

export const Navbar = () => {
  const { user, logout } = useAuth();

  return (
    <nav className="bg-white/80 backdrop-blur-md border-b border-muted sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-6 md:px-12 lg:px-20">
        <div className="flex items-center justify-between h-16">
          <Link to="/dashboard" className="flex items-center gap-2" data-testid="logo-link">
            <ShieldCheck className="w-8 h-8 text-primary" />
            <span className="font-heading font-bold text-xl">CyberWise</span>
          </Link>

          <div className="flex items-center gap-6">
            <Link
              to="/dashboard"
              className="flex items-center gap-2 text-muted-foreground hover:text-primary transition-colors"
              data-testid="nav-dashboard"
            >
              <TrendingUp className="w-5 h-5" />
              <span className="hidden md:inline font-medium">Dashboard</span>
            </Link>
            <Link
              to="/chat"
              className="flex items-center gap-2 text-muted-foreground hover:text-primary transition-colors"
              data-testid="nav-chat"
            >
              <MessageSquare className="w-5 h-5" />
              <span className="hidden md:inline font-medium">Chat</span>
            </Link>
            <Link
              to="/modules"
              className="flex items-center gap-2 text-muted-foreground hover:text-primary transition-colors"
              data-testid="nav-modules"
            >
              <Trophy className="w-5 h-5" />
              <span className="hidden md:inline font-medium">Modules</span>
            </Link>

            <div className="flex items-center gap-3 ml-4 pl-4 border-l border-muted">
              <span className="text-sm font-medium text-foreground">{user?.username}</span>
              <button
                onClick={logout}
                className="p-2 rounded-full hover:bg-muted transition-colors"
                data-testid="logout-button"
                title="Logout"
              >
                <LogOut className="w-5 h-5 text-muted-foreground" />
              </button>
            </div>
          </div>
        </div>
      </div>
    </nav>
  );
};
