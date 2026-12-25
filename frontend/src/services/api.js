import axios from "axios";

const STORAGE_KEY = "smart-meeting-api-url";
const envBaseUrl = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

export function getApiBaseUrl() {
  if (typeof window === "undefined") return envBaseUrl;
  return (window.localStorage.getItem(STORAGE_KEY) || envBaseUrl).replace(/\/+$/, "");
}

export function setApiBaseUrl(value) {
  const normalized = value.trim().replace(/\/+$/, "");
  if (!/^https?:\/\//i.test(normalized)) {
    throw new Error("آدرس سرور باید با http:// یا https:// شروع شود.");
  }
  window.localStorage.setItem(STORAGE_KEY, normalized);
  api.defaults.baseURL = normalized;
  return normalized;
}

export const api = axios.create({
  baseURL: getApiBaseUrl(),
  timeout: 0,
});

export const meetingApi = {
  upload: (formData, onUploadProgress) => api.post("/api/v1/meetings/analyze", formData, { onUploadProgress }),
  getAll: () => api.get("/api/v1/meetings"),
  getById: (meetingId) => api.get(`/api/v1/meetings/${meetingId}`),
  getStatus: (meetingId) => api.get(`/api/v1/meetings/${meetingId}/status`),
  rename: (meetingId, title) => api.patch(`/api/v1/meetings/${meetingId}/title`, { title }),
  updateTranscript: (meetingId, text) => api.patch(`/api/v1/meetings/${meetingId}/transcript`, { text }),
  analyzeIntelligence: (meetingId) => api.post(`/api/v1/meetings/${meetingId}/intelligence`),
  reprocess: (meetingId) => api.post(`/api/v1/meetings/${meetingId}/reprocess`),
  delete: (meetingId) => api.delete(`/api/v1/meetings/${meetingId}`),
  health: () => api.get("/health", { timeout: 5000 }),
  exportUrl: (meetingId, format) => `${api.defaults.baseURL}/api/v1/meetings/${meetingId}/export/${format}`,
};
