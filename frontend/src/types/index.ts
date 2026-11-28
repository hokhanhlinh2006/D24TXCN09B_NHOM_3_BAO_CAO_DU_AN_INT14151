export interface PredictRequest {
  message: string;
}

export interface PredictResponse {
  id: number;
  message: string;
  prediction: 'spam' | 'ham';
  is_spam: boolean;
  confidence: number;
  confidence_percentage: string;
  model_name: string;
  created_at: string;
}

export interface HistoryItem {
  id: number;
  message_text: string;
  prediction: 'spam' | 'ham';
  is_spam: boolean;
  confidence: number;
  model_name: string;
  created_at: string;
}

export interface HistoryResponse {
  total: number;
  limit: number;
  offset: number;
  items: HistoryItem[];
}

export interface ModelInfo {
  key?: string;
  name: string;
  algorithm: string;
  status: string;
  accuracy: number;
  precision: number;
  recall: number;
  f1_score: number;
  train_samples: number;
  test_samples: number;
}

export interface ModelComparison {
  Model: string;
  Algorithm: string;
  Accuracy: string;
  'Precision (Spam)': string;
  'Recall (Spam)': string;
  'F1-Score (Spam)': string;
  'TN (Ham đúng)': number | string;
  'FP (Đoán nhầm Spam)': number | string;
  'FN (Bỏ sót Spam)': number | string;
  'TP (Bắt đúng Spam)': number | string;
  Status: string;
}

export interface DashboardResponse {
  total_scanned: number;
  total_spam: number;
  total_ham: number;
  spam_percentage: number;
  ham_percentage: number;
  total_feedbacks: number;
  model_info: ModelInfo;
  model_comparisons: ModelComparison[];
  recent_activity: HistoryItem[];
}

export interface FeedbackRequest {
  prediction_id?: number;
  message: string;
  actual_label: 'spam' | 'ham';
  predicted_label?: string;
  user_note?: string;
}

export interface FeedbackResponse {
  status: string;
  message: string;
  feedback_id: number;
}

export interface HealthResponse {
  status: string;
  model_loaded: boolean;
  model_name: string;
  database_connected: boolean;
  version: string;
}
