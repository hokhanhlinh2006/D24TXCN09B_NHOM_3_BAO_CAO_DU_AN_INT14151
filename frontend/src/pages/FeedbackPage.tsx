import React, { useState, useEffect } from 'react';
import { Send, CheckCircle2, ThumbsUp, HelpCircle } from 'lucide-react';
import { api } from '../services/api';
import { FeedbackRequest } from '../types';

interface FeedbackPageProps {
  initialData?: {
    message: string;
    prediction_id?: number;
    predicted_label?: string;
  } | null;
  showToast: (type: 'success' | 'error' | 'warning' | 'info', message: string, title?: string) => void;
  onClearInitialData?: () => void;
}

export const FeedbackPage: React.FC<FeedbackPageProps> = ({ initialData, showToast, onClearInitialData }) => {
  const [message, setMessage] = useState('');
  const [actualLabel, setActualLabel] = useState<'spam' | 'ham'>('spam');
  const [predictedLabel, setPredictedLabel] = useState<string>('');
  const [predictionId, setPredictionId] = useState<number | undefined>(undefined);
  const [userNote, setUserNote] = useState('');
  const [loading, setLoading] = useState(false);
  const [submitted, setSubmitted] = useState(false);

  useEffect(() => {
    if (initialData) {
      setMessage(initialData.message || '');
      setPredictionId(initialData.prediction_id);
      setPredictedLabel(initialData.predicted_label || '');
      // Mặc định nhãn đúng là nhãn ngược lại với AI đã dự đoán
      if (initialData.predicted_label) {
        setActualLabel(initialData.predicted_label === 'spam' ? 'ham' : 'spam');
      }
    }
  }, [initialData]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const trimmed = message.trim();
    if (!trimmed) {
      showToast('warning', 'Vui lòng nhập nội dung tin nhắn cần phản hồi.', 'Thiếu thông tin');
      return;
    }

    setLoading(true);
    try {
      const payload: FeedbackRequest = {
        prediction_id: predictionId,
        message: trimmed,
        actual_label: actualLabel,
        predicted_label: predictedLabel || undefined,
        user_note: userNote.trim() || undefined,
      };

      const res = await api.submitFeedback(payload);
      showToast('success', res.message, 'Gửi phản hồi thành công');
      setSubmitted(true);
      if (onClearInitialData) onClearInitialData();
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : 'Lỗi khi gửi phản hồi tới hệ thống.';
      showToast('error', msg, 'Lỗi gửi phản hồi');
    } finally {
      setLoading(false);
    }
  };

  const handleResetForm = () => {
    setMessage('');
    setPredictionId(undefined);
    setPredictedLabel('');
    setUserNote('');
    setSubmitted(false);
    if (onClearInitialData) onClearInitialData();
  };

  return (
    <div className="page-container feedback-page">
      <div className="page-header">
        <h1 className="page-title">Gửi Phản Hồi Khi AI Phân Loại Sai</h1>
        <p className="page-desc">
          Ý kiến đóng góp của bạn là dữ liệu quý báu giúp quy trình MLOps thu thập các trường hợp ngoại lệ (Edge Cases) và cải thiện độ chính xác cho lần huấn luyện tiếp theo.
        </p>
      </div>

      <div className="feedback-layout">
        {/* Cột Form Phản Hồi */}
        <div className="feedback-card">
          {submitted ? (
            <div className="feedback-success-card">
              <div className="success-icon-wrap">
                <CheckCircle2 size={54} className="text-success" />
              </div>
              <h2 className="success-title">Cảm ơn bạn đã đóng góp phản hồi!</h2>
              <p className="success-desc">
                Nội dung tin nhắn và nhãn hiệu chỉnh đã được ghi nhận vào cơ sở dữ liệu SQLite (bảng <code>feedbacks</code>) để phục vụ quy trình đánh giá và huấn luyện lại mô hình (Retraining Loop).
              </p>
              <button className="btn btn-primary mt-4" onClick={handleResetForm}>
                <span>Gửi phản hồi cho tin nhắn khác</span>
              </button>
            </div>
          ) : (
            <form onSubmit={handleSubmit}>
              {predictionId && (
                <div className="feedback-alert-box">
                  <span className="font-semibold">Đang phản hồi cho lượt kiểm tra: #{predictionId}</span>
                  {predictedLabel && (
                    <span className="ml-2 text-muted">
                      (Mô hình đã đoán nhầm là: <strong>{predictedLabel.toUpperCase()}</strong>)
                    </span>
                  )}
                </div>
              )}

              {/* Ô nhập nội dung */}
              <div className="form-group">
                <label className="form-label" htmlFor="feedback-message">
                  Nội dung tin nhắn cần hiệu chỉnh: <span className="text-danger">*</span>
                </label>
                <textarea
                  id="feedback-message"
                  className="message-textarea"
                  rows={4}
                  placeholder="Dán nội dung tin nhắn mà AI đã đoán sai vào đây..."
                  value={message}
                  onChange={(e) => setMessage(e.target.value)}
                  disabled={loading}
                  required
                />
              </div>

              {/* Chọn nhãn thực tế đúng */}
              <div className="form-group">
                <label className="form-label">
                  Nhãn thực tế chính xác của tin nhắn này là: <span className="text-danger">*</span>
                </label>
                <div className="label-selector-grid">
                  <label className={`label-card-radio ${actualLabel === 'spam' ? 'selected spam' : ''}`}>
                    <input
                      type="radio"
                      name="actual_label"
                      value="spam"
                      checked={actualLabel === 'spam'}
                      onChange={() => setActualLabel('spam')}
                    />
                    <div className="radio-content">
                      <span className="radio-title font-red">SPAM (Tin rác / Độc hại)</span>
                      <span className="radio-desc">Tin nhắn chứa link lừa đảo, quảng cáo cá độ, tin giả mạo</span>
                    </div>
                  </label>

                  <label className={`label-card-radio ${actualLabel === 'ham' ? 'selected ham' : ''}`}>
                    <input
                      type="radio"
                      name="actual_label"
                      value="ham"
                      checked={actualLabel === 'ham'}
                      onChange={() => setActualLabel('ham')}
                    />
                    <div className="radio-content">
                      <span className="radio-title font-green">HAM (Tin nhắn bình thường)</span>
                      <span className="radio-desc">Tin nhắn an toàn giữa người thân, đồng nghiệp hoặc thông báo hợp lệ</span>
                    </div>
                  </label>
                </div>
              </div>

              {/* Ghi chú thêm lý do */}
              <div className="form-group">
                <label className="form-label" htmlFor="feedback-note">
                  Lý do hoặc dấu hiệu nhận biết (Tùy chọn):
                </label>
                <input
                  type="text"
                  id="feedback-note"
                  className="text-input"
                  placeholder="Ví dụ: Tin này dùng từ lóng lừa đảo, link rút gọn lạ, v.v."
                  value={userNote}
                  onChange={(e) => setUserNote(e.target.value)}
                  disabled={loading}
                  maxLength={500}
                />
              </div>

              <div className="form-actions">
                <button type="submit" className="btn btn-primary" disabled={loading || !message.trim()}>
                  {loading ? (
                    <>
                      <span className="spinner"></span>
                      <span>Đang lưu phản hồi...</span>
                    </>
                  ) : (
                    <>
                      <Send size={18} />
                      <span>Gửi phản hồi cho hệ thống</span>
                    </>
                  )}
                </button>
              </div>
            </form>
          )}
        </div>

        {/* Cột Thông Tin MLOps Loop */}
        <div className="feedback-info-col">
          <div className="info-box">
            <h3 className="info-title">
              <ThumbsUp size={20} />
              <span>Tại sao phản hồi lại quan trọng?</span>
            </h3>
            <p className="info-text">
              Trong kiến trúc <strong>MLOps thực tế</strong>, các mô hình học máy (Machine Learning) không cố định mãi mãi mà luôn phải đối mặt với hiện tượng <strong>Data Drift</strong> (kẻ phát tán spam liên tục thay đổi cú pháp, dùng tiếng lóng hoặc URL mới để qua mặt AI).
            </p>
            <ul className="info-list">
              <li>Mỗi phản hồi gửi về được lưu vào bảng <code>feedbacks</code> trong SQLite.</li>
              <li>Bộ phận kỹ thuật kiểm tra và gắn nhãn lại cho tập dữ liệu bổ sung.</li>
              <li>Tự động kích hoạt quy trình <strong>Retraining Pipeline</strong> để cập nhật trọng số mô hình mới.</li>
            </ul>
          </div>

          <div className="info-box-secondary">
            <h4 className="info-sub-title">
              <HelpCircle size={18} />
              <span>Gợi ý nhận biết tin nhắn Spam:</span>
            </h4>
            <p className="info-text-sm">
              - Tin nhắn giục giã khẩn cấp: <em>"URGENT", "Immediate action required"</em>.<br />
              - Hứa hẹn giải thưởng vô căn cứ: <em>"You won £100,000", "Claim your free gift"</em>.<br />
              - Yêu cầu gọi đến đầu số lạ hoặc bấm vào đường link rút gọn đáng ngờ.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};
