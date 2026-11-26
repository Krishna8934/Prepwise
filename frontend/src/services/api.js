import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 45000,
});

export const getStoredGroqKey = () => {
  return localStorage.getItem('prepwise_groq_api_key') || import.meta.env.VITE_GROQ_API_KEY || '';
};

export const setStoredGroqKey = (key) => {
  if (key) {
    localStorage.setItem('prepwise_groq_api_key', key.trim());
  } else {
    localStorage.removeItem('prepwise_groq_api_key');
  }
};

api.interceptors.request.use((config) => {
  const storedKey = getStoredGroqKey();
  if (storedKey) {
    config.headers['X-Groq-Api-Key'] = storedKey;
  }
  return config;
});

export const checkHealth = async () => {
  try {
    const res = await api.get('/api/health');
    return res.data;
  } catch (error) {
    return { status: 'offline', groq_connected: false };
  }
};

export const updateGroqKey = async (apiKey) => {
  const cleaned = (apiKey || '').trim();
  const res = await api.post('/api/config/groq-key', { api_key: cleaned }, {
    headers: { 'X-Groq-Api-Key': cleaned }
  });
  if (res.data?.success) {
    setStoredGroqKey(cleaned);
  }
  return res.data;
};


export const uploadResumePdf = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  const res = await api.post('/api/resume/upload', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  return res.data;
};

export const analyzeResumeText = async (resumeText) => {
  const res = await api.post('/api/resume/analyze-text', { resume_text: resumeText });
  return res.data;
};

export const createInterviewSession = async (payload) => {
  const res = await api.post('/api/interview/create', payload);
  return res.data;
};

export const getCompanyPlans = async () => {
  try {
    const res = await api.get('/api/interview/company-plans');
    return res.data;
  } catch (err) {
    return null;
  }
};

export const submitInterviewAnswer = async (sessionId, answerText, responseTime = null, isRetry = false, previousScore = null) => {
  const res = await api.post(`/api/interview/${sessionId}/answer`, {
    answer_text: answerText,
    response_time_seconds: responseTime,
    is_retry: isRetry,
    previous_score: previousScore,
  });
  return res.data;
};

export const retryInterviewAnswer = async (sessionId, answerText, previousScore = null, responseTime = null) => {
  const res = await api.post(`/api/interview/${sessionId}/retry-answer`, {
    answer_text: answerText,
    previous_score: previousScore,
    response_time_seconds: responseTime,
  });
  return res.data;
};

export const getInterviewStatus = async (sessionId) => {
  const res = await api.get(`/api/interview/${sessionId}/status`);
  return res.data;
};

export const forceCompleteInterview = async (sessionId) => {
  const res = await api.post(`/api/interview/${sessionId}/complete`);
  return res.data;
};

export const getInterviewReport = async (sessionId) => {
  const res = await api.get(`/api/interview/${sessionId}/report`);
  return res.data;
};

export const getInterviewHistory = async () => {
  try {
    const res = await api.get('/api/interview/history');
    return res.data;
  } catch (err) {
    return { history: [], last_score: null, current_score: null, improvement_trend: null, recurring_weak_topics: [] };
  }
};

export const clearInterviewHistory = async () => {
  const res = await api.post('/api/interview/history/clear');
  return res.data;
};

// Cheatsheet module APIs
export const getCheatsheetsList = async () => {
  try {
    const res = await api.get('/api/cheatsheet/list');
    return res.data;
  } catch (err) {
    return null;
  }
};

export const getCompanyCheatsheet = async (companyName) => {
  try {
    const res = await api.get(`/api/cheatsheet/${encodeURIComponent(companyName)}`);
    return res.data;
  } catch (err) {
    return null;
  }
};

export const generateCustomCheatsheet = async (payload) => {
  const res = await api.post('/api/cheatsheet/generate', payload);
  return res.data;
};

export const getCheatsheetQuickTips = async () => {
  try {
    const res = await api.get('/api/cheatsheet/quick-tips/all');
    return res.data;
  } catch (err) {
    return { success: false, tips: [] };
  }
};

export default api;


