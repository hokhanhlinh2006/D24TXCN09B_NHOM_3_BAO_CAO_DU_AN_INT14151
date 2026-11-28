import React, { useState, useEffect } from 'react';
import { Send, CheckCircle2, ShieldAlert, ShieldCheck, Sparkles, Flag } from 'lucide-react';
import { api } from '../services/api';
import { PredictResponse } from '../types';

interface CheckMessagePageProps {
  onReportMisclassification: (data: { message: string; prediction_id?: number; predicted_label?: string }) => void;
  showToast: (type: 'success' | 'error' | 'warning' | 'info', message: string, title?: string) => void;
}

export const CheckMessagePage: React.FC<CheckMessagePageProps> = ({ onReportMisclassification, showToast }) => {
  const [message, setMessage] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<PredictResponse | null>(null);

  useEffect(() => {
    const params = new URLSearchParams(window.location.search);
    const auto = params.get('auto');
    if (auto === 'spam') {
      const msg = 'URGENT! You have won a 1 week FREE membership in our £100,000 prize jackpot! Txt CLAIM to 81010 to receive. T&C apply.';
      setMessage(msg);
      api.predict({ message: msg }).then(setResult).catch(console.error);
    } else if (auto === 'ham') {
      const msg = 'Hey buddy, are we still meeting up for lunch at the cafeteria at 12:30 PM today? Let me know!';
      setMessage(msg);
      api.predict({ message: msg }).then(setResult).catch(console.error);
    }
  }, []);

  // Mẫu tin nhắn thử nghiệm nhanh
  const sampleMessages = [
    {
      title: 'Trúng thưởng lừa đảo (Spam)',
      text: 'URGENT! You have won a 1 week FREE membership in our £100,000 prize jackpot! Txt CLAIM to 81010 to receive. T&C apply.',
      type: 'spam',
    },
    {
      title: 'Quảng cáo mã độc (Spam)',
      text: 'Congratulations! You have been selected for a free $1,000 gift card. Click http://scam-claim.xyz/bonus to get yours now!',
      type: 'spam',
    },
    {
      title: 'Hẹn bạn bè (Ham)',
      text: 'Hey buddy, are we still meeting up for lunch at the cafeteria at 12:30 PM today? Let me know!',
      type: 'ham',
    },
    {
      title: 'Xác nhận công việc (Ham)',
      text: 'Good morning, please review the attached project report before our team meeting this afternoon. Thanks.',
      type: 'ham',
    },
  ];

  const handleCheck = async (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    const trimmed = message.trim();

    if (!trimmed) {
      showToast('warning', 'Vui lòng nhập nội dung tin nhắn trước khi kiểm tra.', 'Thiếu thông tin');
      return;
    }

    setLoading(true);
    try {
      const response = await api.predict({ message: trimmed });
      setResult(response);
      showToast('success', `Đã phân loại thành công: ${response.prediction.toUpperCase()}`, 'Hoàn tất');
    } catch (err: unknown) {
      const errorMsg = err instanceof Error ? err.message : 'Lỗi khi gọi API phân loại tin nhắn.';
      showToast('error', errorMsg, 'Lỗi phân loại');
    } finally {
      setLoading(false);
    }
  };

  const handleUseSample = (sampleText: string) => {
    setMessage(sampleText);
    setResult(null);
  };

  return (
    <div className="page-container check-page">
      <div className="page-header">
        <h1 className="page-title">Kiểm tra Tin nhắn Spam & Độc hại</h1>
        <p className="page-desc">
          Nhập nội dung tin nhắn SMS hoặc văn bản cần kiểm tra. Mô hình AI sẽ phân tích và đưa ra đánh giá tức thì kèm độ tin cậy.
        </p>
      </div>

      <div className="check-layout">
        {/* Form nhập liệu */}
        <div className="input-card">
          <form onSubmit={handleCheck}>
            <div className="form-group">
              <div className="form-header">
                <label htmlFor="message-input" className="form-label">
                  Nội dung tin nhắn cần phân loại:
                </label>
                <span className="char-count">{message.length} ký tự</span>
              </div>
              <textarea
                id="message-input"
                className="message-textarea"
                rows={5}
                placeholder="Dán hoặc nhập nội dung tin nhắn vào đây... Ví dụ: Win a free ticket, Click here, v.v."
                value={message}
                onChange={(e) => setMessage(e.target.value)}
                disabled={loading}
              />
            </div>

            <div className="form-actions">
              <button
                type="submit"
                className="btn btn-primary btn-submit"
                disabled={loading || !message.trim()}
              >
                {loading ? (
                  <>
                    <span className="spinner"></span>
                    <span>AI đang phân tích...</span>
                  </>
                ) : (
                  <>
                    <Send size={18} />
                    <span>Kiểm tra ngay</span>
                  </>
                )}
              </button>

              {message && (
                <button
                  type="button"
                  className="btn btn-secondary"
                  onClick={() => {
                    setMessage('');
                    setResult(null);
                  }}
                  disabled={loading}
                >
                  Xóa trắng
                </button>
              )}
            </div>
          </form>

          {/* Mẫu thử nhanh */}
          <div className="sample-section">
            <div className="sample-title">
              <Sparkles size={16} />
              <span>Tin nhắn mẫu để kiểm tra nhanh:</span>
            </div>
            <div className="sample-grid">
              {sampleMessages.map((sample, idx) => (
                <button
                  key={idx}
                  type="button"
                  className={`sample-btn ${sample.type}`}
                  onClick={() => handleUseSample(sample.text)}
                  disabled={loading}
                >
                  <span className="sample-tag">{sample.type.toUpperCase()}</span>
                  <span className="sample-btn-text">{sample.title}</span>
                </button>
              ))}
            </div>
          </div>
        </div>

        {/* Kết quả phân loại */}
        <div className="result-area">
          {result ? (
            <div className={`result-card ${result.is_spam ? 'result-spam' : 'result-ham'}`}>
              <div className="result-header">
                <div className="result-badge-container">
                  {result.is_spam ? (
                    <div className="result-pill spam">
                      <ShieldAlert size={28} />
                      <div className="pill-text">
                        <span className="pill-title">CẢNH BÁO: SPAM / TIN NHẮN ĐỘC HẠI</span>
                        <span className="pill-desc">Tin nhắn chứa dấu hiệu quảng cáo rác, lừa đảo hoặc spam</span>
                      </div>
                    </div>
                  ) : (
                    <div className="result-pill ham">
                      <ShieldCheck size={28} />
                      <div className="pill-text">
                        <span className="pill-title">TIN NHẮN HỢP LỆ (HAM)</span>
                        <span className="pill-desc">Nội dung an toàn, không phát hiện dấu hiệu độc hại</span>
                      </div>
                    </div>
                  )}
                </div>
              </div>

              <div className="result-details">
                {/* Thanh đo độ tin cậy */}
                <div className="confidence-meter-container">
                  <div className="confidence-label">
                    <span>Độ tin cậy của AI (Confidence Score):</span>
                    <strong className="confidence-value">{result.confidence_percentage}</strong>
                  </div>
                  <div className="meter-track">
                    <div
                      className={`meter-bar ${result.is_spam ? 'bar-spam' : 'bar-ham'}`}
                      style={{ width: `${Math.round(result.confidence * 100)}%` }}
                    ></div>
                  </div>
                </div>

                <div className="meta-info-grid">
                  <div className="meta-item">
                    <span className="meta-key">Mô hình AI:</span>
                    <span className="meta-val font-mono">{result.model_name}</span>
                  </div>
                  <div className="meta-item">
                    <span className="meta-key">Mã định danh ID:</span>
                    <span className="meta-val font-mono">#{result.id}</span>
                  </div>
                  <div className="meta-item">
                    <span className="meta-key">Thời gian phân loại:</span>
                    <span className="meta-val">{result.created_at}</span>
                  </div>
                </div>

                {/* Nút báo cáo sai */}
                <div className="result-actions">
                  <button
                    type="button"
                    className="btn btn-warning-outline"
                    onClick={() =>
                      onReportMisclassification({
                        message: result.message,
                        prediction_id: result.id,
                        predicted_label: result.prediction,
                      })
                    }
                  >
                    <Flag size={16} />
                    <span>AI phân loại sai? Gửi báo cáo phản hồi</span>
                  </button>
                </div>
              </div>
            </div>
          ) : (
            <div className="result-empty-card">
              <div className="empty-icon">
                <CheckCircle2 size={48} />
              </div>
              <h3>Chưa có dữ liệu kiểm tra</h3>
              <p>Hãy nhập nội dung tin nhắn ở bảng bên trái hoặc chọn một tin nhắn mẫu rồi bấm "Kiểm tra ngay".</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
