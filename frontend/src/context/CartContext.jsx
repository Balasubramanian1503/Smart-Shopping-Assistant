import React, { createContext, useContext, useState, useEffect } from 'react';
import { cartAPI, wishlistAPI } from '../services/api';
import { useAuth } from './AuthContext';

const CartContext = createContext();

export const CartProvider = ({ children }) => {
  const { isAuthenticated } = useAuth();
  const [cart, setCart] = useState({ items: [], subtotal: 0, item_count: 0 });
  const [wishlist, setWishlist] = useState([]);
  const [loadingCart, setLoadingCart] = useState(false);
  const [toastMessage, setToastMessage] = useState(null);

  const showToast = (msg, type = 'info') => {
    setToastMessage({ message: msg, type });
    setTimeout(() => setToastMessage(null), 3500);
  };

  const fetchCart = async () => {
    if (!isAuthenticated) {
      setCart({ items: [], subtotal: 0, item_count: 0 });
      return;
    }
    try {
      setLoadingCart(true);
      const res = await cartAPI.getCart();
      setCart(res.data);
    } catch (err) {
      console.error("Cart fetch error:", err);
    } finally {
      setLoadingCart(false);
    }
  };

  const fetchWishlist = async () => {
    if (!isAuthenticated) {
      setWishlist([]);
      return;
    }
    try {
      const res = await wishlistAPI.getWishlist();
      setWishlist(res.data);
    } catch (err) {
      console.error("Wishlist fetch error:", err);
    }
  };

  useEffect(() => {
    fetchCart();
    fetchWishlist();
  }, [isAuthenticated]);

  const addToCart = async (productId, quantity = 1) => {
    if (!isAuthenticated) {
      showToast('Please login to add items to cart', 'error');
      return false;
    }
    try {
      const res = await cartAPI.addToCart(productId, quantity);
      showToast(res.data.message || 'Added to cart!', 'success');
      await fetchCart();
      return true;
    } catch (err) {
      showToast(err.response?.data?.message || 'Failed to add item', 'error');
      return false;
    }
  };

  const updateQuantity = async (cartId, newQuantity) => {
    try {
      await cartAPI.updateQuantity(cartId, newQuantity);
      await fetchCart();
    } catch (err) {
      showToast('Failed to update cart', 'error');
    }
  };

  const removeFromCart = async (cartId) => {
    try {
      await cartAPI.removeFromCart(cartId);
      showToast('Item removed from cart', 'info');
      await fetchCart();
    } catch (err) {
      showToast('Failed to remove item', 'error');
    }
  };

  const toggleWishlist = async (productId) => {
    if (!isAuthenticated) {
      showToast('Please login to manage wishlist', 'error');
      return false;
    }
    try {
      const res = await wishlistAPI.toggleWishlist(productId);
      showToast(res.data.message, 'success');
      await fetchWishlist();
      return res.data.is_in_wishlist;
    } catch (err) {
      showToast('Failed to update wishlist', 'error');
      return false;
    }
  };

  const isInWishlist = (productId) => {
    return wishlist.some(item => item.product_id === productId);
  };

  const clearCartState = () => {
    setCart({ items: [], subtotal: 0, item_count: 0 });
  };

  return (
    <CartContext.Provider value={{
      cart,
      wishlist,
      loadingCart,
      toastMessage,
      showToast,
      fetchCart,
      fetchWishlist,
      addToCart,
      updateQuantity,
      removeFromCart,
      toggleWishlist,
      isInWishlist,
      clearCartState
    }}>
      {children}
    </CartContext.Provider>
  );
};

export const useCart = () => useContext(CartContext);
