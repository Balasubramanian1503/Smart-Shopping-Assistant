import React, { useState, useEffect } from 'react';
import { adminAPI, productsAPI } from '../services/api';
import { Users, Package, ShoppingBag, DollarSign, Search, AlertCircle, Plus, Edit2, Trash2, ShieldCheck, CheckCircle2, Clock } from 'lucide-react';

const AdminDashboard = () => {
  const [stats, setStats] = useState(null);
  const [products, setProducts] = useState([]);
  const [orders, setOrders] = useState([]);
  const [usersList, setUsersList] = useState([]);
  const [loading, setLoading] = useState(true);

  const [activeTab, setActiveTab] = useState('analytics'); // analytics, products, orders, users

  // Product Modal State
  const [isProductModalOpen, setIsProductModalOpen] = useState(false);
  const [editingProductId, setEditingProductId] = useState(null);
  const [productForm, setProductForm] = useState({
    name: '',
    category: 'Laptops',
    brand: '',
    price: '',
    discount: '0',
    stock: '50',
    description: '',
    image_url: 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500',
    specifications: '{"ram": "16GB", "storage": "512GB SSD"}'
  });

  const fetchData = async () => {
    setLoading(true);
    try {
      const [statsRes, prodRes, orderRes, userRes] = await Promise.all([
        adminAPI.getAnalytics(),
        productsAPI.getProducts(),
        adminAPI.getOrders(),
        adminAPI.getUsers()
      ]);
      setStats(statsRes.data);
      setProducts(prodRes.data);
      setOrders(orderRes.data);
      setUsersList(userRes.data);
    } catch (err) {
      console.error("Admin dashboard fetch error:", err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const handleOpenAddProduct = () => {
    setEditingProductId(null);
    setProductForm({
      name: '',
      category: 'Laptops',
      brand: '',
      price: '',
      discount: '0',
      stock: '50',
      description: '',
      image_url: 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500',
      specifications: '{"ram": "16GB", "storage": "512GB SSD"}'
    });
    setIsProductModalOpen(true);
  };

  const handleOpenEditProduct = (prod) => {
    setEditingProductId(prod.id);
    setProductForm({
      name: prod.name,
      category: prod.category,
      brand: prod.brand,
      price: prod.price.toString(),
      discount: (prod.discount || 0).toString(),
      stock: (prod.stock || 50).toString(),
      description: prod.description || '',
      image_url: prod.image_url || '',
      specifications: JSON.stringify(prod.specifications || {})
    });
    setIsProductModalOpen(true);
  };

  const handleSaveProduct = async (e) => {
    e.preventDefault();
    try {
      let specsObj = {};
      try {
        specsObj = JSON.parse(productForm.specifications);
      } catch (e) {
        specsObj = { note: productForm.specifications };
      }

      const payload = {
        name: productForm.name,
        category: productForm.category,
        brand: productForm.brand,
        price: parseFloat(productForm.price),
        discount: parseFloat(productForm.discount),
        stock: parseInt(productForm.stock),
        description: productForm.description,
        image_url: productForm.image_url,
        specifications: specsObj
      };

      if (editingProductId) {
        await adminAPI.updateProduct(editingProductId, payload);
      } else {
        await adminAPI.createProduct(payload);
      }

      setIsProductModalOpen(false);
      await fetchData();
    } catch (err) {
      alert("Failed to save product: " + (err.response?.data?.message || err.message));
    }
  };

  const handleDeleteProduct = async (id) => {
    if (!window.confirm("Are you sure you want to delete this product?")) return;
    try {
      await adminAPI.deleteProduct(id);
      await fetchData();
    } catch (err) {
      alert("Failed to delete product");
    }
  };

  const handleUpdateOrderStatus = async (orderId, newStatus) => {
    try {
      await adminAPI.updateOrderStatus(orderId, newStatus);
      await fetchData();
    } catch (err) {
      alert("Failed to update status");
    }
  };

  if (loading) {
    return (
      <div className="max-w-6xl mx-auto py-20 text-center text-slate-400 animate-pulse">
        Loading Admin Analytics & Management Center...
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto space-y-8 pb-16">
      
      {/* Top Banner */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 border-b border-slate-800 pb-6">
        <div>
          <div className="flex items-center space-x-2">
            <span className="px-2.5 py-0.5 rounded-md bg-amber-500/20 text-amber-300 border border-amber-500/30 text-xs font-bold uppercase">
              Admin Portal
            </span>
            <h1 className="text-2xl font-extrabold text-white tracking-tight">Management & Analytics Dashboard</h1>
          </div>
          <p className="text-xs text-slate-400 mt-1">Full-stack administrative control center for products, orders, users, and AI search tracking</p>
        </div>

        {/* Navigation Tabs */}
        <div className="flex space-x-2 bg-slate-900 p-1.5 rounded-xl border border-slate-800">
          {['analytics', 'products', 'orders', 'users'].map((tab) => (
            <button
              key={tab}
              onClick={() => setActiveTab(tab)}
              className={`px-3 py-1.5 rounded-lg text-xs font-bold uppercase tracking-wider transition-colors ${
                activeTab === tab
                  ? 'bg-indigo-600 text-white shadow-md'
                  : 'text-slate-400 hover:text-white'
              }`}
            >
              {tab}
            </button>
          ))}
        </div>
      </div>

      {/* KPI Metric Cards */}
      {stats && (
        <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
          <div className="p-5 rounded-2xl glass-panel border border-slate-800 flex items-center space-x-4">
            <div className="p-3 rounded-xl bg-indigo-500/10 border border-indigo-500/20 text-indigo-400">
              <Users className="w-6 h-6" />
            </div>
            <div>
              <span className="text-xs text-slate-400 font-semibold block">Total Customers</span>
              <span className="text-2xl font-extrabold text-white">{stats.total_users}</span>
            </div>
          </div>

          <div className="p-5 rounded-2xl glass-panel border border-slate-800 flex items-center space-x-4">
            <div className="p-3 rounded-xl bg-purple-500/10 border border-purple-500/20 text-purple-400">
              <Package className="w-6 h-6" />
            </div>
            <div>
              <span className="text-xs text-slate-400 font-semibold block">Total Products</span>
              <span className="text-2xl font-extrabold text-white">{stats.total_products}</span>
            </div>
          </div>

          <div className="p-5 rounded-2xl glass-panel border border-slate-800 flex items-center space-x-4">
            <div className="p-3 rounded-xl bg-emerald-500/10 border border-emerald-500/20 text-emerald-400">
              <ShoppingBag className="w-6 h-6" />
            </div>
            <div>
              <span className="text-xs text-slate-400 font-semibold block">Total Orders</span>
              <span className="text-2xl font-extrabold text-white">{stats.total_orders}</span>
            </div>
          </div>

          <div className="p-5 rounded-2xl glass-panel border border-slate-800 flex items-center space-x-4">
            <div className="p-3 rounded-xl bg-amber-500/10 border border-amber-500/20 text-amber-400">
              <DollarSign className="w-6 h-6" />
            </div>
            <div>
              <span className="text-xs text-slate-400 font-semibold block">Total Sales Revenue</span>
              <span className="text-2xl font-extrabold text-white">₹{stats.total_sales.toLocaleString('en-IN')}</span>
            </div>
          </div>
        </div>
      )}

      {/* Tab 1: AI Search Analytics */}
      {activeTab === 'analytics' && stats && (
        <div className="space-y-8 animate-fadeIn">
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            
            {/* Most Searched Categories */}
            <div className="glass-panel p-6 rounded-3xl border border-slate-800 space-y-4">
              <h3 className="text-base font-bold text-white flex items-center space-x-2">
                <Search className="w-5 h-5 text-indigo-400" />
                <span>Most Searched Categories (Chatbot Analytics)</span>
              </h3>

              <div className="space-y-3">
                {stats.top_searched_categories.length === 0 ? (
                  <p className="text-xs text-slate-400 italic">No search query logs recorded yet.</p>
                ) : (
                  stats.top_searched_categories.map((cat, idx) => (
                    <div key={idx} className="space-y-1">
                      <div className="flex justify-between text-xs font-semibold text-slate-300">
                        <span>{cat.category}</span>
                        <span className="text-indigo-400">{cat.count} searches</span>
                      </div>
                      <div className="h-2 w-full rounded-full bg-slate-900 overflow-hidden">
                        <div
                          style={{ width: `${Math.min(100, cat.count * 20)}%` }}
                          className="h-full bg-indigo-500 rounded-full"
                        />
                      </div>
                    </div>
                  ))
                )}
              </div>
            </div>

            {/* Budget Distribution */}
            <div className="glass-panel p-6 rounded-3xl border border-slate-800 space-y-4">
              <h3 className="text-base font-bold text-white flex items-center space-x-2">
                <DollarSign className="w-5 h-5 text-emerald-400" />
                <span>Customer Budget Distribution Analysis</span>
              </h3>

              <div className="space-y-3">
                {stats.budget_distribution.map((item, idx) => (
                  <div key={idx} className="flex items-center justify-between p-3 rounded-xl bg-slate-900/60 border border-slate-800 text-xs">
                    <span className="font-semibold text-slate-300">{item.range}</span>
                    <span className="font-bold text-indigo-300 bg-indigo-500/20 px-2.5 py-0.5 rounded-full border border-indigo-500/30">
                      {item.count} queries
                    </span>
                  </div>
                ))}
              </div>
            </div>

          </div>

          {/* Recent Query Logs */}
          <div className="glass-panel p-6 rounded-3xl border border-slate-800 space-y-4">
            <h3 className="text-base font-bold text-white">Live Search Query Trail Log</h3>

            <div className="overflow-x-auto border border-slate-800 rounded-2xl">
              <table className="w-full text-left text-xs">
                <thead className="bg-slate-950 text-slate-400 uppercase text-[10px] tracking-wider border-b border-slate-800">
                  <tr>
                    <th className="p-3">Query Text</th>
                    <th className="p-3">Extracted Category</th>
                    <th className="p-3">Budget</th>
                    <th className="p-3">Intent</th>
                    <th className="p-3">Results Count</th>
                    <th className="p-3">Timestamp</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 text-slate-300">
                  {stats.recent_queries.map((q) => (
                    <tr key={q.id} className="hover:bg-slate-900/40">
                      <td className="p-3 font-semibold text-white">"{q.query}"</td>
                      <td className="p-3">{q.extracted_category || 'General'}</td>
                      <td className="p-3 font-mono">{q.budget ? `₹${q.budget.toLocaleString('en-IN')}` : 'N/A'}</td>
                      <td className="p-3 font-mono text-indigo-300">{q.intent}</td>
                      <td className="p-3 font-bold">{q.result_count} items</td>
                      <td className="p-3 text-slate-500">{new Date(q.created_at).toLocaleTimeString('en-IN')}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

        </div>
      )}

      {/* Tab 2: Products CRUD Management */}
      {activeTab === 'products' && (
        <div className="space-y-6 animate-fadeIn">
          <div className="flex justify-between items-center">
            <h3 className="text-lg font-bold text-white">Manage Catalog Products ({products.length})</h3>
            <button
              onClick={handleOpenAddProduct}
              className="px-4 py-2 rounded-xl glow-gradient text-white text-xs font-bold flex items-center space-x-1.5 shadow-md"
            >
              <Plus className="w-4 h-4" />
              <span>Add New Product</span>
            </button>
          </div>

          <div className="border border-slate-800 rounded-2xl overflow-hidden glass-panel">
            <table className="w-full text-left text-xs">
              <thead className="bg-slate-950 text-slate-400 uppercase text-[10px] tracking-wider border-b border-slate-800">
                <tr>
                  <th className="p-3">Product Name</th>
                  <th className="p-3">Category</th>
                  <th className="p-3">Brand</th>
                  <th className="p-3">Price</th>
                  <th className="p-3">Discount</th>
                  <th className="p-3">Stock</th>
                  <th className="p-3 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/60 text-slate-300">
                {products.map((prod) => (
                  <tr key={prod.id} className="hover:bg-slate-900/40">
                    <td className="p-3 flex items-center space-x-3">
                      <img src={prod.image_url} alt="" className="w-10 h-10 rounded-lg object-cover bg-slate-950" />
                      <span className="font-bold text-white max-w-[200px] truncate">{prod.name}</span>
                    </td>
                    <td className="p-3">{prod.category}</td>
                    <td className="p-3">{prod.brand}</td>
                    <td className="p-3 font-bold text-white">₹{prod.price.toLocaleString('en-IN')}</td>
                    <td className="p-3 text-rose-400 font-semibold">{prod.discount}%</td>
                    <td className="p-3 font-mono">{prod.stock}</td>
                    <td className="p-3 text-right space-x-2">
                      <button
                        onClick={() => handleOpenEditProduct(prod)}
                        className="p-1.5 rounded-lg bg-indigo-600/20 text-indigo-300 hover:bg-indigo-600/40 border border-indigo-500/30"
                      >
                        <Edit2 className="w-3.5 h-3.5" />
                      </button>
                      <button
                        onClick={() => handleDeleteProduct(prod.id)}
                        className="p-1.5 rounded-lg bg-rose-600/20 text-rose-300 hover:bg-rose-600/40 border border-rose-500/30"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Tab 3: Orders Status Management */}
      {activeTab === 'orders' && (
        <div className="space-y-6 animate-fadeIn">
          <h3 className="text-lg font-bold text-white">All Customer Orders ({orders.length})</h3>

          <div className="border border-slate-800 rounded-2xl overflow-hidden glass-panel">
            <table className="w-full text-left text-xs">
              <thead className="bg-slate-950 text-slate-400 uppercase text-[10px] tracking-wider border-b border-slate-800">
                <tr>
                  <th className="p-3">Order ID</th>
                  <th className="p-3">Customer</th>
                  <th className="p-3">Amount</th>
                  <th className="p-3">Status</th>
                  <th className="p-3">Date</th>
                  <th className="p-3">Update Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/60 text-slate-300">
                {orders.map((ord) => (
                  <tr key={ord.id} className="hover:bg-slate-900/40">
                    <td className="p-3 font-bold text-white">#{ord.id}</td>
                    <td className="p-3">
                      <div className="font-bold text-white">{ord.user_name}</div>
                      <div className="text-[10px] text-slate-500">{ord.user_email}</div>
                    </td>
                    <td className="p-3 font-extrabold text-white">₹{ord.total_amount.toLocaleString('en-IN')}</td>
                    <td className="p-3 font-bold">{ord.status}</td>
                    <td className="p-3 text-slate-400">{new Date(ord.created_at).toLocaleDateString('en-IN')}</td>
                    <td className="p-3">
                      <select
                        value={ord.status}
                        onChange={(e) => handleUpdateOrderStatus(ord.id, e.target.value)}
                        className="bg-slate-950 border border-slate-800 rounded-lg px-2 py-1 text-xs text-white"
                      >
                        <option value="Pending">Pending</option>
                        <option value="Processing">Processing</option>
                        <option value="Shipped">Shipped</option>
                        <option value="Delivered">Delivered</option>
                        <option value="Cancelled">Cancelled</option>
                      </select>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Tab 4: Users Management */}
      {activeTab === 'users' && (
        <div className="space-y-6 animate-fadeIn">
          <h3 className="text-lg font-bold text-white">Registered Users ({usersList.length})</h3>

          <div className="border border-slate-800 rounded-2xl overflow-hidden glass-panel">
            <table className="w-full text-left text-xs">
              <thead className="bg-slate-950 text-slate-400 uppercase text-[10px] tracking-wider border-b border-slate-800">
                <tr>
                  <th className="p-3">User ID</th>
                  <th className="p-3">Name</th>
                  <th className="p-3">Email</th>
                  <th className="p-3">Role</th>
                  <th className="p-3">Registered Date</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/60 text-slate-300">
                {usersList.map((usr) => (
                  <tr key={usr.id} className="hover:bg-slate-900/40">
                    <td className="p-3 font-mono text-slate-400">#{usr.id}</td>
                    <td className="p-3 font-bold text-white">{usr.name}</td>
                    <td className="p-3">{usr.email}</td>
                    <td className="p-3">
                      <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${usr.role === 'ADMIN' ? 'bg-amber-400/20 text-amber-300' : 'bg-indigo-500/20 text-indigo-300'}`}>
                        {usr.role}
                      </span>
                    </td>
                    <td className="p-3 text-slate-400">{usr.created_at ? new Date(usr.created_at).toLocaleDateString('en-IN') : 'N/A'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Add/Edit Product Modal */}
      {isProductModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/80 backdrop-blur-md">
          <div className="bg-slate-900 border border-slate-800 rounded-3xl p-6 w-full max-w-xl space-y-4 max-h-[90vh] overflow-y-auto">
            <h3 className="text-lg font-bold text-white">
              {editingProductId ? 'Edit Product' : 'Add New Product'}
            </h3>

            <form onSubmit={handleSaveProduct} className="space-y-3 text-xs">
              <div className="space-y-1">
                <label className="text-slate-300 font-semibold">Product Name</label>
                <input
                  type="text"
                  required
                  value={productForm.name}
                  onChange={(e) => setProductForm({ ...productForm, name: e.target.value })}
                  className="w-full bg-slate-950 border border-slate-800 rounded-xl p-2.5 text-white"
                />
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div className="space-y-1">
                  <label className="text-slate-300 font-semibold">Category</label>
                  <input
                    type="text"
                    required
                    value={productForm.category}
                    onChange={(e) => setProductForm({ ...productForm, category: e.target.value })}
                    className="w-full bg-slate-950 border border-slate-800 rounded-xl p-2.5 text-white"
                  />
                </div>

                <div className="space-y-1">
                  <label className="text-slate-300 font-semibold">Brand</label>
                  <input
                    type="text"
                    required
                    value={productForm.brand}
                    onChange={(e) => setProductForm({ ...productForm, brand: e.target.value })}
                    className="w-full bg-slate-950 border border-slate-800 rounded-xl p-2.5 text-white"
                  />
                </div>
              </div>

              <div className="grid grid-cols-3 gap-3">
                <div className="space-y-1">
                  <label className="text-slate-300 font-semibold">Price (₹)</label>
                  <input
                    type="number"
                    required
                    value={productForm.price}
                    onChange={(e) => setProductForm({ ...productForm, price: e.target.value })}
                    className="w-full bg-slate-950 border border-slate-800 rounded-xl p-2.5 text-white"
                  />
                </div>

                <div className="space-y-1">
                  <label className="text-slate-300 font-semibold">Discount (%)</label>
                  <input
                    type="number"
                    value={productForm.discount}
                    onChange={(e) => setProductForm({ ...productForm, discount: e.target.value })}
                    className="w-full bg-slate-950 border border-slate-800 rounded-xl p-2.5 text-white"
                  />
                </div>

                <div className="space-y-1">
                  <label className="text-slate-300 font-semibold">Stock</label>
                  <input
                    type="number"
                    value={productForm.stock}
                    onChange={(e) => setProductForm({ ...productForm, stock: e.target.value })}
                    className="w-full bg-slate-950 border border-slate-800 rounded-xl p-2.5 text-white"
                  />
                </div>
              </div>

              <div className="space-y-1">
                <label className="text-slate-300 font-semibold">Image URL</label>
                <input
                  type="text"
                  value={productForm.image_url}
                  onChange={(e) => setProductForm({ ...productForm, image_url: e.target.value })}
                  className="w-full bg-slate-950 border border-slate-800 rounded-xl p-2.5 text-white"
                />
              </div>

              <div className="space-y-1">
                <label className="text-slate-300 font-semibold">Specifications (JSON format)</label>
                <textarea
                  value={productForm.specifications}
                  onChange={(e) => setProductForm({ ...productForm, specifications: e.target.value })}
                  className="w-full bg-slate-950 border border-slate-800 rounded-xl p-2.5 text-white font-mono h-20"
                />
              </div>

              <div className="flex justify-end space-x-2 pt-2">
                <button
                  type="button"
                  onClick={() => setIsProductModalOpen(false)}
                  className="px-4 py-2 rounded-xl bg-slate-800 text-slate-300 text-xs font-semibold"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-4 py-2 rounded-xl glow-gradient text-white text-xs font-bold"
                >
                  Save Product
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

    </div>
  );
};

export default AdminDashboard;
