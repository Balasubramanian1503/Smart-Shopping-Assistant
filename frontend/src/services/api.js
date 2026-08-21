import axios from 'axios';

const API_BASE_URL = '/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interceptor to attach JWT token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
}, (error) => {
  return Promise.reject(error);
});

export const authAPI = {
  login: (credentials) => api.post('/auth/login', credentials),
  register: (userData) => api.post('/auth/register', userData),
  getMe: () => api.get('/auth/me'),
};

export const productsAPI = {
  getProducts: (params) => api.get('/products', { params }),
  getProductDetail: (id) => api.get(`/products/${id}`),
  getCategories: () => api.get('/categories'),
  getBrands: () => api.get('/brands'),
};

export const cartAPI = {
  getCart: () => api.get('/cart'),
  addToCart: (productId, quantity = 1) => api.post('/cart/add', { product_id: productId, quantity }),
  updateQuantity: (cartId, quantity) => api.put('/cart/update', { cart_id: cartId, quantity }),
  removeFromCart: (cartId) => api.delete(`/cart/remove/${cartId}`),
  clearCart: () => api.delete('/cart/clear'),
};

export const wishlistAPI = {
  getWishlist: () => api.get('/wishlist'),
  toggleWishlist: (productId) => api.post('/wishlist/toggle', { product_id: productId }),
};

export const ordersAPI = {
  getOrders: () => api.get('/orders'),
  getOrderDetail: (id) => api.get(`/orders/${id}`),
  checkout: (shippingAddress) => api.post('/orders/checkout', { shipping_address: shippingAddress }),
};

export const chatAPI = {
  sendMessage: (message, sessionToken) => api.post('/chat', { message, session_token: sessionToken }),
  getHistory: (sessionToken) => api.get('/chat/history', { params: { session_token: sessionToken } }),
};

export const reviewsAPI = {
  addReview: (productId, rating, comment) => api.post('/reviews/add', { product_id: productId, rating, comment }),
  getReviews: (productId) => api.get(`/reviews/product/${productId}`),
};

export const adminAPI = {
  getAnalytics: () => api.get('/admin/analytics'),
  createProduct: (data) => api.post('/admin/products', data),
  updateProduct: (id, data) => api.put(`/admin/products/${id}`, data),
  deleteProduct: (id) => api.delete(`/admin/products/${id}`),
  createCategory: (name) => api.post('/admin/categories', { name }),
  getUsers: () => api.get('/admin/users'),
  updateUserRole: (id, role) => api.put(`/admin/users/${id}/role`, { role }),
  getOrders: () => api.get('/admin/orders'),
  updateOrderStatus: (id, status) => api.put(`/admin/orders/${id}/status`, { status }),
};

export default api;
