import React from 'react';
import { Shield, ShieldCheck, AlertCircle, Home, MessageSquare, LayoutDashboard, History, MessageCircle } from 'lucide-react';

interface NavbarProps {
  activeTab: string;
  setActiveTab: (tab: string) => void;
  isBackendHealthy: boolean | null;
}

export const Navbar: React.FC<NavbarProps> = ({ activeTab, setActiveTab, isBackendHealthy }) => {
  const navItems = [
    { id: 'home', label: 'Trang chủ', icon: Home },
    { id: 'check', label: 'Kiểm tra tin nhắn', icon: MessageSquare },
    { id: 'dashboard', label: 'Admin Dashboard', icon: LayoutDashboard },
    { id: 'history', label: 'Lịch sử quét', icon: History },
    { id: 'feedback', label: 'Gửi phản hồi', icon: MessageCircle },
  ];

  return (
    <header className="navbar-container">
      <div className="navbar-inner">
        {/* Brand Logo */}
        <div className="navbar-brand" onClick={() => setActiveTab('home')}>
          <div className="logo-badge">
            <Shield className="logo-icon" />
          </div>
          <div className="brand-text">
            <span className="brand-title">Smart Anti-Spam</span>
            <span className="brand-badge">AI 2.0</span>
          </div>
        </div>

        {/* Navigation Menu */}
        <nav className="nav-links">
          {navItems.map((item) => {
            const Icon = item.icon;
            const isActive = activeTab === item.id;
            return (
              <button
                key={item.id}
                onClick={() => setActiveTab(item.id)}
                className={`nav-button ${isActive ? 'active' : ''}`}
              >
                <Icon className="nav-icon" />
                <span>{item.label}</span>
              </button>
            );
          })}
        </nav>

        {/* Backend Status Indicator */}
        <div className="status-indicator">
          {isBackendHealthy === true ? (
            <div className="status-pill status-healthy" title="FastAPI Backend đang hoạt động bình thường">
              <ShieldCheck className="status-icon" />
              <span>Backend Online</span>
            </div>
          ) : isBackendHealthy === false ? (
            <div className="status-pill status-offline" title="Mất kết nối với Backend tại http://127.0.0.1:8000">
              <AlertCircle className="status-icon" />
              <span>Backend Offline</span>
            </div>
          ) : (
            <div className="status-pill status-checking">
              <span className="status-dot"></span>
              <span>Đang kết nối...</span>
            </div>
          )}
        </div>
      </div>
    </header>
  );
};
