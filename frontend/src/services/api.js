import axios from "axios";

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://localhost:8000",
  timeout: 0,
});

export const meetingApi = {
  upload: (formData, onUploadProgress) => {
    return api.post("/api/v1/meetings/analyze", formData, {
      onUploadProgress,
    });
  },

  getAll: () => {
    return api.get("/api/v1/meetings");
  },

  getById: (meetingId) => {
    return api.get(`/api/v1/meetings/${meetingId}`);
  },

  getStatus: (meetingId) => {
    return api.get(`/api/v1/meetings/${meetingId}/status`);
  },
};
