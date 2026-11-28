import React, { useState, useEffect } from 'react';
import { Navbar } from './components/Navbar';
import { Footer } from './components/Footer';
import { Toast, ToastMessage } from './components/Toast';
import { HomePage } from './pages/HomePage';
import { CheckMessagePage } from './pages/CheckMessagePage';
import { DashboardPage } from './pages/DashboardPage';
import { HistoryPage } from './pages/HistoryPage';
import { FeedbackPage } from './pages/FeedbackPage';
import { api } from './services/api';

export const App: React.FC = () => {
  const getInitialTab = () => {
    const params = new URLSearchParams(window.location.search);
    const tabParam = params.get('tab');
    if (tabParam && ['home', 'check', 'dashboard', 'history', 'feedback'].includes(tabParam)) {
      return tabParam;
    }
    const hash = window.location.hash.replace('#', '');
    if (['home', 'check', 'dashboard', 'history', 'feedback'].includes(hash)) {
      return hash;
    }
    return 'home';
  };
  const [activeTab, setActiveTab] = useState<string>(getInitialTab);
  const [isBackendHealthy, setIsBackendHealthy] = useState<boolean | null>(null);
  const [toasts, setToasts] = useState<ToastMessage[]>([]);
  
  // Dữ liệu chuyển giao khi người dùng bấm "Báo cáo phân loại sai"
  const [prefilledFeedback, setPrefilledFeedback] = useState<{
    message: string;
    prediction_id?: number;
    predicted_label?: string;
  } | null>(null);

  // Hiển thị thông báo Toast
  const showToast = (type: 'success' | 'error' | 'warning' | 'info', message: string, title?: string) => {
    const id = Date.now().toString() + Math.random().toString(36).substring(2, 5);
    setToasts((prev) => [...prev, { id, type, message, title }]);
  };

  const handleDismissToast = (id: string) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  };

  // Kiểm tra sức khỏe Backend khi nạp ứng dụng
  const checkServerStatus = async () => {
    try {
      const res = await api.checkHealth();
      setIsBackendHealthy(res.status === 'healthy');
    } catch {
      setIsBackendHealthy(false);
    }
  };

  useEffect(() => {
    checkServerStatus();
    const interval = setInterval(checkServerStatus, 15000);
    return () => clearInterval(interval);
  }, []);

  // Xử lý khi bấm nút "Báo cáo sai" từ trang Kiểm tra hoặc Lịch sử
  const handleReportMisclassification = (data: {
    message: string;
    prediction_id?: number;
    predicted_label?: string;
  }) => {
    setPrefilledFeedback(data);
    setActiveTab('feedback');
    showToast('info', 'Đã chuyển nội dung tin nhắn sang trang Phản hồi để bạn hiệu chỉnh nhãn đúng.');
  };

  return (
    <div className="app-shell">
      <Navbar activeTab={activeTab} setActiveTab={setActiveTab} isBackendHealthy={isBackendHealthy} />

      <main className="main-content">
        {activeTab === 'home' && <HomePage setActiveTab={setActiveTab} />}
        {activeTab === 'check' && (
          <CheckMessagePage
            onReportMisclassification={handleReportMisclassification}
            showToast={showToast}
          />
        )}
        {activeTab === 'dashboard' && <DashboardPage showToast={showToast} />}
        {activeTab === 'history' && (
          <HistoryPage
            onReportMisclassification={handleReportMisclassification}
            showToast={showToast}
          />
        )}
        {activeTab === 'feedback' && (
          <FeedbackPage
            initialData={prefilledFeedback}
            showToast={showToast}
            onClearInitialData={() => setPrefilledFeedback(null)}
          />
        )}
      </main>

      <Footer />
      <Toast toasts={toasts} onDismiss={handleDismissToast} />
    </div>
  );
};

export default App;
