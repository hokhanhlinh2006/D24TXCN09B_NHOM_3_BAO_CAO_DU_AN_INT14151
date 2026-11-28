import React, { useEffect, useState } from 'react';
import { Search, RefreshCw, Copy, Check, Flag, ChevronLeft, ChevronRight } from 'lucide-react';
import { api } from '../services/api';
import { HistoryItem } from '../types';

interface HistoryPageProps {
  onReportMisclassification: (data: { message: string; prediction_id?: number; predicted_label?: string }) => void;
  showToast: (type: 'success' | 'error' | 'warning' | 'info', message: string, title?: string) => void;
}

export const HistoryPage: React.FC<HistoryPageProps> = ({ onReportMisclassification, showToast }) => {
  const [items, setItems] = useState<HistoryItem[]>([]);
  const [total, setTotal] = useState(0);
  const [limit] = useState(15);
  const [offset, setOffset] = useState(0);
  const [labelFilter, setLabelFilter] = useState<'all' | 'spam' | 'ham'>('all');
  const [searchQuery, setSearchQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [copiedId, setCopiedId] = useState<number | null>(null);

  const fetchHistory = async () => {
    try {
      setLoading(true);
      const res = await api.getHistory(limit, offset, labelFilter);
      setItems(res.items);
      setTotal(res.total);
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : 'Lỗi khi tải lịch sử.';
      showToast('error', msg, 'Lỗi nạp lịch sử');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchHistory();
  }, [offset, labelFilter]);

  const handleCopy = (text: string, id: number) => {
    navigator.clipboard.writeText(text);
    setCopiedId(id);
    showToast('info', 'Đã sao chép nội dung tin nhắn vào clipboard.');
    setTimeout(() => setCopiedId(null), 2000);
  };

  const filteredItems = items.filter((item) =>
    searchQuery.trim() === ''
      ? true
      : item.message_text.toLowerCase().includes(searchQuery.toLowerCase())
  );

  const currentPage = Math.floor(offset / limit) + 1;
  const totalPages = Math.ceil(total / limit) || 1;

  return (
    <div className="page-container history-page">
      <div className="page-header flex-between">
        <div>
          <h1 className="page-title">Lịch sử Kiểm tra Tin nhắn</h1>
          <p className="page-desc">
            Danh sách tất cả các tin nhắn đã được hệ thống phân tích, lưu trữ tự động trong SQLite.
          </p>
        </div>
        <button className="btn btn-secondary" onClick={fetchHistory} disabled={loading}>
          <RefreshCw size={16} className={loading ? 'spin' : ''} />
          <span>Làm mới</span>
        </button>
      </div>

      {/* Bộ lọc và Tìm kiếm */}
      <div className="history-filter-card">
        <div className="filter-tabs">
          <button
            className={`filter-tab ${labelFilter === 'all' ? 'active' : ''}`}
            onClick={() => {
              setLabelFilter('all');
              setOffset(0);
            }}
          >
            Tất cả ({total})
          </button>
          <button
            className={`filter-tab ${labelFilter === 'spam' ? 'active spam' : ''}`}
            onClick={() => {
              setLabelFilter('spam');
              setOffset(0);
            }}
          >
            Chỉ Spam
          </button>
          <button
            className={`filter-tab ${labelFilter === 'ham' ? 'active ham' : ''}`}
            onClick={() => {
              setLabelFilter('ham');
              setOffset(0);
            }}
          >
            Chỉ Ham
          </button>
        </div>

        <div className="search-box">
          <Search size={16} className="search-icon" />
          <input
            type="text"
            className="search-input"
            placeholder="Tìm kiếm nhanh trong trang hiện tại..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
          />
        </div>
      </div>

      {/* Bảng dữ liệu */}
      <div className="table-card">
        <div className="table-responsive">
          <table className="data-table">
            <thead>
              <tr>
                <th style={{ width: '80px' }}>ID</th>
                <th>Nội dung tin nhắn</th>
                <th style={{ width: '130px' }}>Kết quả AI</th>
                <th style={{ width: '120px' }}>Độ tin cậy</th>
                <th style={{ width: '180px' }}>Mô hình</th>
                <th style={{ width: '160px' }}>Thời gian</th>
                <th style={{ width: '110px', textAlign: 'center' }}>Thao tác</th>
              </tr>
            </thead>
            <tbody>
              {loading ? (
                <tr>
                  <td colSpan={7} className="text-center py-8">
                    <span className="spinner"></span>
                    <span className="ml-2 text-muted">Đang tải lịch sử...</span>
                  </td>
                </tr>
              ) : filteredItems.length > 0 ? (
                filteredItems.map((item) => (
                  <tr key={item.id}>
                    <td className="font-mono text-muted">#{item.id}</td>
                    <td className="message-content-cell">
                      <p className="message-text-preview" title={item.message_text}>
                        {item.message_text}
                      </p>
                    </td>
                    <td>
                      <span className={`badge-pill ${item.is_spam ? 'badge-spam' : 'badge-ham'}`}>
                        {item.prediction.toUpperCase()}
                      </span>
                    </td>
                    <td className="font-mono">
                      <strong>{(item.confidence * 100).toFixed(1)}%</strong>
                    </td>
                    <td className="text-sm text-muted">{item.model_name}</td>
                    <td className="text-sm text-muted">{item.created_at}</td>
                    <td>
                      <div className="action-buttons">
                        <button
                          type="button"
                          className="btn-icon"
                          title="Sao chép nội dung"
                          onClick={() => handleCopy(item.message_text, item.id)}
                        >
                          {copiedId === item.id ? <Check size={16} className="text-success" /> : <Copy size={16} />}
                        </button>
                        <button
                          type="button"
                          className="btn-icon"
                          title="Báo cáo phân loại sai"
                          onClick={() =>
                            onReportMisclassification({
                              message: item.message_text,
                              prediction_id: item.id,
                              predicted_label: item.prediction,
                            })
                          }
                        >
                          <Flag size={16} />
                        </button>
                      </div>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan={7} className="text-center py-8 text-muted">
                    Không tìm thấy bản ghi nào phù hợp.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>

        {/* Phân trang */}
        <div className="pagination-bar">
          <span className="pagination-info">
            Trang {currentPage} / {totalPages} (Tổng cộng {total} bản ghi)
          </span>

          <div className="pagination-controls">
            <button
              className="btn btn-secondary btn-sm"
              disabled={offset === 0 || loading}
              onClick={() => setOffset(Math.max(0, offset - limit))}
            >
              <ChevronLeft size={16} />
              <span>Trang trước</span>
            </button>
            <button
              className="btn btn-secondary btn-sm"
              disabled={offset + limit >= total || loading}
              onClick={() => setOffset(offset + limit)}
            >
              <span>Trang sau</span>
              <ChevronRight size={16} />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
