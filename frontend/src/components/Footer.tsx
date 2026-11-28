import React from 'react';
import { Shield, ExternalLink, BookOpen } from 'lucide-react';

export const Footer: React.FC = () => {
  return (
    <footer className="footer-container">
      <div className="footer-inner">
        <div className="footer-col">
          <div className="footer-brand">
            <Shield className="footer-logo" />
            <span>Smart Anti-Spam System</span>
          </div>
          <p className="footer-desc">
            Hệ thống lọc Spam và tin nhắn độc hại trên nền tảng nhắn tin sử dụng Trí tuệ nhân tạo (Machine Learning & Deep Learning).
          </p>
        </div>

        <div className="footer-col">
          <h4 className="footer-heading">Công nghệ sử dụng</h4>
          <ul className="footer-list">
            <li>Backend: Python + FastAPI + SQLite</li>
            <li>Frontend: React 18 + TypeScript + Vite</li>
            <li>Machine Learning: Scikit-learn, PyTorch, Transformers</li>
            <li>Mô hình: SVM, Random Forest, Bi-GRU, DistilBERT</li>
          </ul>
        </div>

        <div className="footer-col">
          <h4 className="footer-heading">Liên kết & Tài liệu</h4>
          <div className="footer-links">
            <a href="http://127.0.0.1:8000/docs" target="_blank" rel="noreferrer" className="footer-link">
              <BookOpen size={16} />
              <span>Swagger API Docs</span>
            </a>
            <a href="https://archive.ics.uci.edu/dataset/228/sms+spam+collection" target="_blank" rel="noreferrer" className="footer-link">
              <ExternalLink size={16} />
              <span>UCI SMS Spam Dataset</span>
            </a>
          </div>
          <p className="copyright-text">
            Đồ án môn học: Phát triển hệ thống thông minh &copy; {new Date().getFullYear()}
          </p>
        </div>
      </div>
    </footer>
  );
};
