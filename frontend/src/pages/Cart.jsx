import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useCart } from '../context/CartContext';
import { ordersAPI } from '../services/api';
import { Trash2, ShoppingBag, ArrowRight, ShieldCheck } from 'lucide-react';

const Cart = () => {
  const { cart, updateQuantity, removeFromCart, clearCartState, showToast } = useCart();
  const [shippingAddress, setShippingAddress] = useState('Flat 402, Green Valley Apartments, MG Road, Bengaluru, India');
  const [placingOrder, setPlacingOrder] = useState(false);
  const navigate = useNavigate();

  const handleCheckout = async () => {
    if (cart.items.length === 0 || placingOrder) return;

    setPlacingOrder(true);
    try {
      const res = await ordersAPI.checkout(shippingAddress);
      showToast('Order placed successfully!', 'success');
      clearCartState();
      navigate('/orders');
    } catch (err) {
      showToast(err.response?.data?.message || 'Checkout failed', 'error');
    } finally {
      setPlacingOrder(false);
    }
  };

  if (cart.items.length === 0) {
    return (
      <div className="max-w-4xl mx-auto py-20 text-center space-y-4">
        <div className="w-16 h-16 rounded-full bg-slate-900 border border-slate-800 flex items-center justify-center mx-auto text-slate-500">
          <ShoppingBag className="w-8 h-8" />
        </div>
        <h2 className="text-xl font-bold text-white">Your Cart is Empty</h2>
        <p className="text-xs text-slate-400 max-w-sm mx-auto">
          Explore our product catalog or use our AI assistant to find items matching your budget!
        </p>
        <Link
          to="/products"
          className="inline-flex items-center space-x-2 px-5 py-2.5 rounded-xl glow-gradient text-white text-xs font-bold shadow-lg"
        >
          <span>Start Shopping</span>
          <ArrowRight className="w-4 h-4" />
        </Link>
      </div>
    );
  }

  return (
    <div className="max-w-5xl mx-auto space-y-8 pb-16">
      <h1 className="text-2xl font-extrabold text-white tracking-tight">Shopping Cart ({cart.item_count} Items)</h1>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        
        {/* Cart Items List */}
        <div className="lg:col-span-2 space-y-4">
          {cart.items.map((item) => {
            const product = item.product;
            if (!product) return null;

            return (
              <div
                key={item.id}
                className="p-4 rounded-2xl glass-panel border border-slate-800 flex items-center space-x-4"
              >
                <img
                  src={product.image_url}
                  alt={product.name}
                  className="w-20 h-20 rounded-xl object-cover border border-slate-800 bg-slate-950 flex-shrink-0"
                />

                <div className="flex-1 min-w-0">
                  <span className="text-[10px] font-bold text-indigo-400 uppercase tracking-wider">{product.brand}</span>
                  <Link to={`/products/${product.id}`} className="block font-bold text-sm text-white truncate hover:text-indigo-400">
                    {product.name}
                  </Link>

                  <div className="text-sm font-extrabold text-white mt-1">
                    ₹{product.discounted_price.toLocaleString('en-IN')}
                    {product.discount > 0 && (
                      <span className="text-xs text-slate-500 line-through ml-2 font-normal">
                        ₹{product.price.toLocaleString('en-IN')}
                      </span>
                    )}
                  </div>
                </div>

                {/* Quantity Controls & Delete */}
                <div className="flex items-center space-x-3">
                  <div className="flex items-center border border-slate-800 rounded-lg bg-slate-950 px-2 py-1 space-x-2">
                    <button
                      onClick={() => updateQuantity(item.id, item.quantity - 1)}
                      className="text-slate-400 hover:text-white font-bold text-xs"
                    >
                      -
                    </button>
                    <span className="text-xs font-bold text-white">{item.quantity}</span>
                    <button
                      onClick={() => updateQuantity(item.id, item.quantity + 1)}
                      className="text-slate-400 hover:text-white font-bold text-xs"
                    >
                      +
                    </button>
                  </div>

                  <button
                    onClick={() => removeFromCart(item.id)}
                    className="p-2 text-slate-500 hover:text-rose-400 rounded-lg hover:bg-slate-900 transition-colors"
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </div>
            );
          })}
        </div>

        {/* Order Summary Sidebar */}
        <div className="lg:col-span-1 glass-panel p-6 rounded-3xl border border-slate-800 space-y-6 h-fit">
          <h3 className="text-base font-bold text-white border-b border-slate-800 pb-3">Order Summary</h3>

          <div className="space-y-2 text-xs text-slate-300">
            <div className="flex justify-between">
              <span>Subtotal ({cart.item_count} items):</span>
              <span className="font-bold text-white">₹{cart.subtotal.toLocaleString('en-IN')}</span>
            </div>

            <div className="flex justify-between">
              <span>Delivery Fee:</span>
              <span className="text-emerald-400 font-semibold">FREE</span>
            </div>

            <div className="flex justify-between pt-3 border-t border-slate-800 text-sm font-extrabold text-white">
              <span>Total Amount:</span>
              <span className="text-indigo-400">₹{cart.subtotal.toLocaleString('en-IN')}</span>
            </div>
          </div>

          {/* Delivery Address input */}
          <div className="space-y-1.5">
            <label className="text-xs font-semibold text-slate-300 block">Shipping Address</label>
            <textarea
              value={shippingAddress}
              onChange={(e) => setShippingAddress(e.target.value)}
              className="w-full bg-slate-950 border border-slate-800 rounded-xl p-2.5 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-indigo-500 h-20"
            />
          </div>

          <button
            onClick={handleCheckout}
            disabled={placingOrder}
            className="w-full py-3 rounded-xl glow-gradient text-white font-extrabold text-xs shadow-lg shadow-indigo-600/30 hover:scale-[1.02] transition-transform disabled:opacity-50"
          >
            {placingOrder ? 'Processing Order...' : 'Proceed to Checkout'}
          </button>

          <div className="flex items-center justify-center space-x-1 text-[11px] text-slate-400 pt-2">
            <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" />
            <span>Secure SSL Encrypted Checkout</span>
          </div>
        </div>

      </div>
    </div>
  );
};

export default Cart;
