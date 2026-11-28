import React from 'react';
import { ShieldCheck, Zap, BarChart3, ArrowRight, RefreshCw, Cpu, Database } from 'lucide-react';

interface HomePageProps {
  setActiveTab: (tab: string) => void;
}

export const HomePage: React.FC<HomePageProps> = ({ setActiveTab }) => {
  return (
    <div className="page-container home-page">
      {/* Hero Section */}
      <section className="hero-section">
        <div className="hero-badge">
          <ShieldCheck size={16} />
          <span>Đề tài Nghiên cứu & Phát triển Hệ thống Thông minh</span>
        </div>
        <h1 className="hero-title">
          Smart Anti-Spam & Malicious Content Filtering System
        </h1>
        <p className="hero-subtitle">
          Hệ thống phát hiện và ngăn chặn tin nhắn rác, lừa đảo và nội dung độc hại trên nền tảng tin nhắn số, ứng dụng kết hợp giữa Machine Learning cổ điển và Deep Learning tiên tiến.
        </p>

        <div className="hero-actions">
          <button className="btn btn-primary btn-lg" onClick={() => setActiveTab('check')}>
            <span>Kiểm tra tin nhắn ngay</span>
            <ArrowRight size={18} />
          </button>
          <button className="btn btn-secondary btn-lg" onClick={() => setActiveTab('dashboard')}>
            <BarChart3 size={18} />
            <span>Xem Admin Dashboard</span>
          </button>
        </div>

        {/* Quick Stats Banner */}
        <div className="hero-metrics">
          <div className="metric-box">
            <span className="metric-val">99.28%</span>
            <span className="metric-label">Precision cao nhất (Random Forest)</span>
          </div>
          <div className="metric-divider"></div>
          <div className="metric-box">
            <span className="metric-val">&lt; 10ms</span>
            <span className="metric-label">Thời gian phản hồi suy luận</span>
          </div>
          <div className="metric-divider"></div>
          <div className="metric-box">
            <span className="metric-val">5.574</span>
            <span className="metric-label">Mẫu dữ liệu thực tế (UCI Dataset)</span>
          </div>
          <div className="metric-divider"></div>
          <div className="metric-box">
            <span className="metric-val">4 Mô hình</span>
            <span className="metric-label">Nghiên cứu & Thực nghiệm so sánh</span>
          </div>
        </div>
      </section>

      {/* Feature Grid */}
      <section className="features-section">
        <div className="section-header">
          <h2 className="section-title">Tính năng nổi bật của Hệ thống</h2>
          <p className="section-desc">Được thiết kế hoàn chỉnh từ khâu nghiên cứu dữ liệu, huấn luyện mô hình cho đến giao diện người dùng thực tế.</p>
        </div>

        <div className="features-grid">
          <div className="feature-card">
            <div className="feature-icon-wrapper blue">
              <Zap size={24} />
            </div>
            <h3 className="feature-title">Phân loại thời gian thực</h3>
            <p className="feature-desc">
              Tiếp nhận văn bản tin nhắn qua REST API, làm sạch dữ liệu, trích xuất đặc trưng TF-IDF và đưa ra nhãn Spam/Ham cùng độ tin cậy trong tích tắc.
            </p>
          </div>

          <div className="feature-card">
            <div className="feature-icon-wrapper purple">
              <Cpu size={24} />
            </div>
            <h3 className="feature-title">Đa mô hình AI thông minh</h3>
            <p className="feature-desc">
              Nghiên cứu và so sánh khách quan giữa SVM, Random Forest, Bi-GRU và DistilBERT. Hỗ trợ chuyển đổi mô hình phục vụ ngay trên giao diện Admin.
            </p>
          </div>

          <div className="feature-card">
            <div className="feature-icon-wrapper green">
              <RefreshCw size={24} />
            </div>
            <h3 className="feature-title">Vòng lặp phản hồi (MLOps)</h3>
            <p className="feature-desc">
              Cho phép người dùng báo cáo khi AI phân loại nhầm. Dữ liệu phản hồi được lưu trữ trong SQLite phục vụ quy trình đánh giá và huấn luyện lại.
            </p>
          </div>

          <div className="feature-card">
            <div className="feature-icon-wrapper amber">
              <Database size={24} />
            </div>
            <h3 className="feature-title">Lưu trữ & Thống kê minh bạch</h3>
            <p className="feature-desc">
              Toàn bộ lịch sử quét tin nhắn, ma trận nhầm lẫn (Confusion Matrix) và các chỉ số đo lường thực tế đều được hiển thị rõ ràng, không dùng số liệu giả.
            </p>
          </div>
        </div>
      </section>

      {/* Workflow Section */}
      <section className="workflow-section">
        <div className="section-header">
          <h2 className="section-title">Quy trình xử lý của Hệ thống</h2>
          <p className="section-desc">Các bước xử lý khép kín từ lúc người dùng gửi tin nhắn đến khi nhận kết quả.</p>
        </div>

        <div className="workflow-steps">
          <div className="step-card">
            <div className="step-number">01</div>
            <h4 className="step-title">Nhập tin nhắn</h4>
            <p className="step-desc">Người dùng nhập hoặc dán nội dung tin nhắn SMS cần kiểm tra vào giao diện web.</p>
          </div>
          <div className="step-arrow">&rarr;</div>

          <div className="step-card">
            <div className="step-number">02</div>
            <h4 className="step-title">Tiền xử lý NLP</h4>
            <p className="step-desc">FastAPI Backend chuẩn hóa URL, số điện thoại, ký tự đặc biệt và trích xuất vector TF-IDF.</p>
          </div>
          <div className="step-arrow">&rarr;</div>

          <div className="step-card">
            <div className="step-number">03</div>
            <h4 className="step-title">AI Dự đoán</h4>
            <p className="step-desc">Mô hình Machine Learning (SVM/Random Forest) tính toán xác suất và đưa ra nhãn Spam hoặc Ham.</p>
          </div>
          <div className="step-arrow">&rarr;</div>

          <div className="step-card">
            <div className="step-number">04</div>
            <h4 className="step-title">Lưu trữ & Phản hồi</h4>
            <p className="step-desc">Kết quả được hiển thị kèm độ tin cậy và tự động ghi vào SQLite. Người dùng có thể báo cáo nếu AI đoán sai.</p>
          </div>
        </div>
      </section>
    </div>
  );
};
