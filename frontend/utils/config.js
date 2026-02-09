/**
 * Frontend Configuration
 */

export const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

export const COLORS = {
  primary: '#10b981',
  secondary: '#06b6d4',
  danger: '#ef4444',
  warning: '#f59e0b',
  light: '#f3f4f6',
  dark: '#1f2937',
};

export const ROUTES = {
  HOME: '/',
  SHOP: '/shop',
  BLOG: '/blog',
  LOGIN: '/login',
  SIGNUP: '/signup',
  DASHBOARD: '/dashboard',
  CART: '/cart',
  CHECKOUT: '/checkout',
  PROFILE: '/profile',
  ORDERS: '/orders',
};

export const PAYMENT_METHODS = [
  { id: 'card', name: 'Credit/Debit Card' },
  { id: 'upi', name: 'UPI' },
  { id: 'wallet', name: 'Digital Wallet' },
  { id: 'net_banking', name: 'Net Banking' },
  { id: 'cod', name: 'Cash on Delivery' },
];
