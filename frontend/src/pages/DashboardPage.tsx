import React, { useEffect, useState } from 'react';
import {
  BarChart3,
  ShieldAlert,
  ShieldCheck,
  MessageSquare,
  MessageCircle,
  RefreshCw,
  Cpu,
  Layers,
  CheckCircle
} from 'lucide-react';
import { api } from '../services/api';
import { DashboardResponse } from '../types';

interface DashboardPageProps {
  showToast: (type: 'success' | 'error' | 'warning' | 'info', message: string, title?: string) => void;
}

export const DashboardPage: React.FC<DashboardPageProps> = ({ showToast }) => {
  const [data, setData] = useState<DashboardResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [switching, setSwitching] = useState(false);

  const fetchDashboard = async () => {
    try {
      setLoading(true);
      const res = await api.getDashboard();
      setData(res);
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : 'Lỗi khi tải dữ liệu thống kê Dashboard.';
      showToast('error', msg, 'Lỗi nạp Dashboard');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDashboard();
    const params = new URLSearchParams(window.location.search);
    if (params.get('view') === 'models') {
      setTimeout(() => {
        const el = document.getElementById('model-switcher-section');
        if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }, 400);
    }
  }, []);

  const handleSwitchModel = async (targetKey: string) => {
    try {
      setSwitching(true);
      const res = await api.switchModel(targetKey);
      showToast('success', res.message, 'Đổi mô hình thành công');
      await fetchDashboard();
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : 'Lỗi khi chuyển đổi mô hình.';
      showToast('error', msg, 'Lỗi chuyển đổi');
    } finally {
      setSwitching(false);
    }
  };

  if (loading && !data) {
    return (
      <div className="page-container dashboard-page">
        <div className="loading-state">
          <span className="spinner lg"></span>
          <p>Đang tổng hợp dữ liệu thống kê thời gian thực từ Backend...</p>
        </div>
      </div>
    );
  }

  const activeKey = data?.model_info?.key || 'svm';

  return (
    <div className="page-container dashboard-page">
      <div className="page-header flex-between">
        <div>
          <h1 className="page-title">Admin Analytics Dashboard</h1>
          <p className="page-desc">
            Theo dõi lưu lượng quét, tỷ lệ tin nhắn rác, hiệu năng các mô hình AI và phản hồi của người dùng.
          </p>
        </div>
        <button className="btn btn-secondary" onClick={fetchDashboard} disabled={loading || switching}>
          <RefreshCw size={16} className={loading ? 'spin' : ''} />
          <span>Làm mới số liệu</span>
        </button>
      </div>

      {data && (
        <>
          {/* Hàng 4 Card Thống Kê Chính */}
          <div className="stats-grid">
            <div className="stat-card">
              <div className="stat-icon-wrapper blue">
                <MessageSquare size={24} />
              </div>
              <div className="stat-content">
                <span className="stat-label">Tổng tin nhắn đã quét</span>
                <span className="stat-number">{data.total_scanned.toLocaleString()}</span>
                <span className="stat-sub">Lưu trữ trong SQLite</span>
              </div>
            </div>

            <div className="stat-card">
              <div className="stat-icon-wrapper red">
                <ShieldAlert size={24} />
              </div>
              <div className="stat-content">
                <span className="stat-label">Tổng tin nhắn Spam</span>
                <span className="stat-number font-red">{data.total_spam.toLocaleString()}</span>
                <span className="stat-sub">Chiếm {data.spam_percentage}% tổng quét</span>
              </div>
            </div>

            <div className="stat-card">
              <div className="stat-icon-wrapper green">
                <ShieldCheck size={24} />
              </div>
              <div className="stat-content">
                <span className="stat-label">Tổng tin nhắn Hợp lệ (Ham)</span>
                <span className="stat-number font-green">{data.total_ham.toLocaleString()}</span>
                <span className="stat-sub">Chiếm {data.ham_percentage}% tổng quét</span>
              </div>
            </div>

            <div className="stat-card">
              <div className="stat-icon-wrapper purple">
                <MessageCircle size={24} />
              </div>
              <div className="stat-content">
                <span className="stat-label">Phản hồi người dùng</span>
                <span className="stat-number">{data.total_feedbacks.toLocaleString()}</span>
                <span className="stat-sub">Dữ liệu phục vụ Retraining</span>
              </div>
            </div>
          </div>

          {/* Biểu đồ phân bổ tỷ lệ Spam vs Ham */}
          <div className="dashboard-section-card">
            <h3 className="card-section-title">
              <BarChart3 size={20} />
              <span>Phân bố Tỷ lệ Tin nhắn (Spam vs Ham)</span>
            </h3>
            <div className="ratio-bar-wrapper">
              <div className="ratio-bar">
                <div
                  className="bar-segment spam"
                  style={{ width: `${Math.max(data.spam_percentage, data.total_scanned === 0 ? 50 : 0)}%` }}
                  title={`Spam: ${data.spam_percentage}%`}
                >
                  {data.total_scanned > 0 && data.spam_percentage >= 10 && `Spam: ${data.spam_percentage}%`}
                </div>
                <div
                  className="bar-segment ham"
                  style={{ width: `${Math.max(data.ham_percentage, data.total_scanned === 0 ? 50 : 0)}%` }}
                  title={`Ham: ${data.ham_percentage}%`}
                >
                  {data.total_scanned > 0 && data.ham_percentage >= 10 && `Ham: ${data.ham_percentage}%`}
                </div>
              </div>
              <div className="ratio-legend">
                <div className="legend-item">
                  <span className="legend-color spam"></span>
                  <span>Spam / Độc hại: {data.total_spam} ({data.spam_percentage}%)</span>
                </div>
                <div className="legend-item">
                  <span className="legend-color ham"></span>
                  <span>Tin nhắn thường: {data.total_ham} ({data.ham_percentage}%)</span>
                </div>
              </div>
            </div>
          </div>

          {/* Mô hình AI đang kích hoạt & Bộ chuyển đổi mô hình (Model Switcher) */}
          <div className="dashboard-section-card" id="model-switcher-section">
            <div className="flex-between model-switch-header">
              <div>
                <h3 className="card-section-title">
                  <Cpu size={20} />
                  <span>Mô hình AI đang phục vụ suy luận</span>
                </h3>
                <p className="card-section-desc">
                  Bạn có thể linh hoạt chuyển đổi mô hình chạy inference giữa SVM và Random Forest ngay lập tức.
                </p>
              </div>

              <div className="model-switch-actions">
                <button
                  type="button"
                  className={`btn ${activeKey === 'svm' ? 'btn-primary' : 'btn-secondary'}`}
                  onClick={() => handleSwitchModel('svm')}
                  disabled={switching || activeKey === 'svm'}
                >
                  {activeKey === 'svm' && <CheckCircle size={16} />}
                  <span>Dùng SVM</span>
                </button>
                <button
                  type="button"
                  className={`btn ${activeKey === 'rf' ? 'btn-primary' : 'btn-secondary'}`}
                  onClick={() => handleSwitchModel('rf')}
                  disabled={switching || activeKey === 'rf'}
                >
                  {activeKey === 'rf' && <CheckCircle size={16} />}
                  <span>Dùng Random Forest</span>
                </button>
              </div>
            </div>

            <div className="active-model-box">
              <div className="model-box-header">
                <span className="model-badge">ĐANG KÍCH HOẠT</span>
                <h4 className="active-model-name">{data.model_info.name}</h4>
                <span className="model-algorithm">Thuật toán: {data.model_info.algorithm}</span>
              </div>

              <div className="model-metrics-row">
                <div className="metric-pill">
                  <span className="pill-k">Accuracy:</span>
                  <span className="pill-v">{(data.model_info.accuracy * 100).toFixed(2)}%</span>
                </div>
                <div className="metric-pill">
                  <span className="pill-k">Precision (Spam):</span>
                  <span className="pill-v">{(data.model_info.precision * 100).toFixed(2)}%</span>
                </div>
                <div className="metric-pill">
                  <span className="pill-k">Recall (Spam):</span>
                  <span className="pill-v">{(data.model_info.recall * 100).toFixed(2)}%</span>
                </div>
                <div className="metric-pill">
                  <span className="pill-k">F1-Score (Spam):</span>
                  <span className="pill-v">{(data.model_info.f1_score * 100).toFixed(2)}%</span>
                </div>
                <div className="metric-pill">
                  <span className="pill-k">Tập kiểm thử Test:</span>
                  <span className="pill-v">{data.model_info.test_samples} mẫu</span>
                </div>
              </div>
            </div>
          </div>

          {/* Bảng so sánh 4 mô hình AI đã nghiên cứu */}
          <div className="dashboard-section-card">
            <h3 className="card-section-title">
              <Layers size={20} />
              <span>Bảng so sánh 4 mô hình AI (Thực nghiệm trên 1.115 mẫu Test độc lập)</span>
            </h3>
            <p className="card-section-desc">
              Toàn bộ số liệu dưới đây được đo đạc trực tiếp sau quá trình huấn luyện và kiểm thử, không sử dụng số liệu giả lập.
            </p>

            <div className="table-responsive">
              <table className="comparison-table">
                <thead>
                  <tr>
                    <th>Mô hình</th>
                    <th>Thuật toán</th>
                    <th>Accuracy</th>
                    <th>Precision (Spam)</th>
                    <th>Recall (Spam)</th>
                    <th>F1-Score</th>
                    <th>Confusion Matrix (TN / FP / FN / TP)</th>
                    <th>Trạng thái</th>
                  </tr>
                </thead>
                <tbody>
                  {data.model_comparisons && data.model_comparisons.length > 0 ? (
                    data.model_comparisons.map((m, idx) => (
                      <tr key={idx} className={m.Model.toLowerCase().includes(activeKey) ? 'highlight-row' : ''}>
                        <td className="font-semibold">
                          {m.Model}
                          {m.Model.toLowerCase().includes(activeKey) && (
                            <span className="active-tag">Active</span>
                          )}
                        </td>
                        <td className="text-muted text-sm">{m.Algorithm}</td>
                        <td className="font-mono">{m.Accuracy}</td>
                        <td className="font-mono text-success font-semibold">{m['Precision (Spam)']}</td>
                        <td className="font-mono">{m['Recall (Spam)']}</td>
                        <td className="font-mono font-semibold">{m['F1-Score (Spam)']}</td>
                        <td className="font-mono text-sm">
                          {m['TN (Ham đúng)'] !== '-' ? (
                            <span>
                              TN: {m['TN (Ham đúng)']} | FP: {m['FP (Đoán nhầm Spam)']} | FN: {m['FN (Bỏ sót Spam)']} | TP: {m['TP (Bắt đúng Spam)']}
                            </span>
                          ) : (
                            <span className="text-muted">-</span>
                          )}
                        </td>
                        <td>
                          <span className={`status-badge ${m.Status === 'Đã chạy thực tế' ? 'ready' : 'pending'}`}>
                            {m.Status}
                          </span>
                        </td>
                      </tr>
                    ))
                  ) : (
                    <tr>
                      <td colSpan={8} className="text-center text-muted">
                        Chưa có dữ liệu so sánh mô hình.
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </div>

          {/* Hoạt động gần đây */}
          <div className="dashboard-section-card">
            <h3 className="card-section-title">
              <MessageSquare size={20} />
              <span>5 Lượt kiểm tra gần nhất</span>
            </h3>
            <div className="table-responsive">
              <table className="simple-table">
                <thead>
                  <tr>
                    <th>ID</th>
                    <th>Nội dung tin nhắn</th>
                    <th>Kết quả AI</th>
                    <th>Độ tin cậy</th>
                    <th>Mô hình</th>
                    <th>Thời gian</th>
                  </tr>
                </thead>
                <tbody>
                  {data.recent_activity.map((item) => (
                    <tr key={item.id}>
                      <td className="font-mono">#{item.id}</td>
                      <td className="truncate-cell" title={item.message_text}>
                        {item.message_text}
                      </td>
                      <td>
                        <span className={`badge-pill ${item.is_spam ? 'badge-spam' : 'badge-ham'}`}>
                          {item.prediction.toUpperCase()}
                        </span>
                      </td>
                      <td className="font-mono">{(item.confidence * 100).toFixed(1)}%</td>
                      <td className="text-sm text-muted">{item.model_name}</td>
                      <td className="text-sm">{item.created_at}</td>
                    </tr>
                  ))}
                  {data.recent_activity.length === 0 && (
                    <tr>
                      <td colSpan={6} className="text-center text-muted">
                        Chưa có tin nhắn nào được kiểm tra.
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </div>
        </>
      )}
    </div>
  );
};
