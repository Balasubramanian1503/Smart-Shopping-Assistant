import React, { useState, useEffect } from 'react';
import { ordersAPI } from '../services/api';
import { Package, Truck, CheckCircle2, Clock, MapPin } from 'lucide-react';
import { Link } from 'react-router-dom';

const Orders = () => {
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchOrders = async () => {
      try {
        const res = await ordersAPI.getOrders();
        setOrders(res.data);
      } catch (err) {
        console.error("Orders fetch error:", err);
      } finally {
        setLoading(false);
      }
    };
    fetchOrders();
  }, []);

  const getStatusBadge = (status) => {
    switch (status) {
      case 'Delivered':
        return <span className="px-2.5 py-1 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 text-xs font-bold flex items-center gap-1"><CheckCircle2 className="w-3.5 h-3.5" />Delivered</span>;
      case 'Shipped':
        return <span className="px-2.5 py-1 rounded-full bg-sky-500/20 text-sky-300 border border-sky-500/30 text-xs font-bold flex items-center gap-1"><Truck className="w-3.5 h-3.5" />Shipped</span>;
      case 'Processing':
        return <span className="px-2.5 py-1 rounded-full bg-indigo-500/20 text-indigo-300 border border-indigo-500/30 text-xs font-bold flex items-center gap-1"><Clock className="w-3.5 h-3.5 animate-spin" />Processing</span>;
      default:
        return <span className="px-2.5 py-1 rounded-full bg-amber-500/20 text-amber-300 border border-amber-500/30 text-xs font-bold">{status}</span>;
    }
  };

  if (loading) {
    return (
      <div className="max-w-4xl mx-auto py-20 text-center text-slate-400 animate-pulse">
        Loading order history...
      </div>
    );
  }

  if (orders.length === 0) {
    return (
      <div className="max-w-4xl mx-auto py-20 text-center space-y-4">
        <div className="w-16 h-16 rounded-full bg-slate-900 border border-slate-800 flex items-center justify-center mx-auto text-slate-500">
          <Package className="w-8 h-8 text-indigo-400" />
        </div>
        <h2 className="text-xl font-bold text-white">No Orders Placed Yet</h2>
        <p className="text-xs text-slate-400 max-w-sm mx-auto">
          When you place orders, your order status and items will be tracked right here!
        </p>
        <Link
          to="/products"
          className="inline-flex items-center space-x-2 px-5 py-2.5 rounded-xl glow-gradient text-white text-xs font-bold shadow-lg"
        >
          <span>Browse Products</span>
        </Link>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto space-y-6 pb-16">
      <h1 className="text-2xl font-extrabold text-white tracking-tight">Order History ({orders.length})</h1>

      <div className="space-y-6">
        {orders.map((order) => (
          <div
            key={order.id}
            className="p-6 rounded-3xl glass-panel border border-slate-800 space-y-4"
          >
            {/* Header */}
            <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-2 border-b border-slate-800 pb-4">
              <div>
                <span className="text-xs text-slate-400">Order ID: <strong className="text-white">#{order.id}</strong></span>
                <div className="text-[11px] text-slate-500">Placed on {new Date(order.created_at).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' })}</div>
              </div>

              <div className="flex items-center space-x-3">
                <span className="text-base font-extrabold text-white">₹{order.total_amount.toLocaleString('en-IN')}</span>
                {getStatusBadge(order.status)}
              </div>
            </div>

            {/* Address */}
            <div className="flex items-start space-x-2 text-xs text-slate-300">
              <MapPin className="w-4 h-4 text-indigo-400 flex-shrink-0 mt-0.5" />
              <span>{order.shipping_address}</span>
            </div>

            {/* Items */}
            <div className="space-y-2 pt-2">
              {order.items.map((item) => (
                <div key={item.id} className="flex items-center justify-between p-3 rounded-xl bg-slate-900/60 border border-slate-800">
                  <div className="flex items-center space-x-3">
                    {item.product_image && (
                      <img src={item.product_image} alt={item.product_name} className="w-12 h-12 rounded-lg object-cover bg-slate-950" />
                    )}
                    <div>
                      <h4 className="text-xs font-bold text-white">{item.product_name}</h4>
                      <span className="text-[10px] text-slate-400">Qty: {item.quantity} × ₹{item.price.toLocaleString('en-IN')}</span>
                    </div>
                  </div>

                  <span className="text-xs font-bold text-slate-200">
                    ₹{(item.quantity * item.price).toLocaleString('en-IN')}
                  </span>
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Orders;
