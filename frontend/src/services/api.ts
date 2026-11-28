import {
  PredictRequest,
  PredictResponse,
  HistoryResponse,
  DashboardResponse,
  FeedbackRequest,
  FeedbackResponse,
  HealthResponse,
  ModelComparison
} from '../types';

const API_BASE_URL = 'http://127.0.0.1:8000/api';

async function request<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
  const url = `${API_BASE_URL}${endpoint}`;
  const defaultHeaders: Record<string, string> = {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
  };

  try {
    const response = await fetch(url, {
      ...options,
      headers: {
        ...defaultHeaders,
        ...(options.headers || {}),
      },
    });

    if (!response.ok) {
      let errorMessage = `Yêu cầu thất bại (${response.status})`;
      try {
        const errorData = await response.json();
        if (errorData.detail) {
          errorMessage = typeof errorData.detail === 'string'
            ? errorData.detail
            : JSON.stringify(errorData.detail);
        } else if (errorData.error) {
          errorMessage = errorData.error;
        }
      } catch {
        // Fallback giữ nguyên errorMessage
      }
      throw new Error(errorMessage);
    }

    return await response.json();
  } catch (err: unknown) {
    if (err instanceof Error) {
      if (err.message.includes('Failed to fetch') || err.message.includes('NetworkError')) {
        throw new Error('Không thể kết nối tới Backend FastAPI (http://127.0.0.1:8000). Vui lòng kiểm tra server đã chạy.');
      }
      throw err;
    }
    throw new Error('Lỗi không xác định khi gọi API.');
  }
}

export const api = {
  // 1. Phân loại tin nhắn
  predict: (data: PredictRequest): Promise<PredictResponse> => {
    return request<PredictResponse>('/predict', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  },

  // 2. Lấy lịch sử quét
  getHistory: (limit: number = 20, offset: number = 0, label?: string): Promise<HistoryResponse> => {
    let endpoint = `/history?limit=${limit}&offset=${offset}`;
    if (label && label !== 'all') {
      endpoint += `&label=${encodeURIComponent(label)}`;
    }
    return request<HistoryResponse>(endpoint);
  },

  // 3. Lấy dữ liệu Dashboard
  getDashboard: (): Promise<DashboardResponse> => {
    return request<DashboardResponse>('/dashboard');
  },

  // 4. Gửi phản hồi người dùng
  submitFeedback: (data: FeedbackRequest): Promise<FeedbackResponse> => {
    return request<FeedbackResponse>('/feedback', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  },

  // 5. Kiểm tra trạng thái hệ thống
  checkHealth: (): Promise<HealthResponse> => {
    return request<HealthResponse>('/health');
  },

  // 6. Lấy bảng so sánh 4 mô hình
  getModelsComparison: (): Promise<{ models: ModelComparison[]; active_model: string }> => {
    return request<{ models: ModelComparison[]; active_model: string }>('/models/comparison');
  },

  // 7. Chuyển đổi mô hình đang chạy
  switchModel: (modelKey: string): Promise<{ status: string; message: string; current_model: unknown }> => {
    return request<{ status: string; message: string; current_model: unknown }>(
      `/models/switch?model_key=${encodeURIComponent(modelKey)}`,
      { method: 'POST' }
    );
  },
};
