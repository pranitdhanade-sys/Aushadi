/**
 * Authentication API service
 */
import axios from 'axios';
import { API_BASE_URL } from '../utils/config';

const api = axios.create({
  baseURL: API_BASE_URL,
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authService = {
  register: (userData) => api.post('/users/register/', userData),
  login: (username, password) => api.post('/users/login/', { username, password }),
  logout: () => api.post('/users/logout/'),
  verifyEmail: (token) => api.get(`/users/verify-email/${token}/`),
  getProfile: () => api.get('/users/profile/'),
  updateProfile: (profileData) => api.put('/users/profile/update/', profileData),
};

export default api;
