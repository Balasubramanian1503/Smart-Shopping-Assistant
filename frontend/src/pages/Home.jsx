import React, { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Sparkles, Search, ShoppingBag, ArrowRight, Laptop, Smartphone, Headphones, Watch, Shirt, Compass, ShieldCheck } from 'lucide-react';
import { productsAPI } from '../services/api';
import ProductCard from '../components/ProductCard';

const Home = ({ onOpenChat }) => {
  const [featuredProducts, setFeaturedProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [heroSearchInput, setHeroSearchInput] = useState('');
  const navigate = useNavigate();

  useEffect(() => {
    const fetchFeatured = async () => {
      try {
        const res = await productsAPI.getProducts({ sort_by: 'rating_desc' });
        setFeaturedProducts(res.data.slice(0, 8));
      } catch (err) {
        console.error("Failed to load featured products:", err);
      } finally {
        setLoading(false);
      }
    };
    fetchFeatured();
  }, []);

  const handleHeroSearch = (e) => {
    e.preventDefault();
    if (!heroSearchInput.trim()) return;
    onOpenChat();
  };

  const categories = [
    { name: 'Laptops', icon: <Laptop className="w-5 h-5 text-indigo-400" /> },
    { name: 'Smartphones', icon: <Smartphone className="w-5 h-5 text-purple-400" /> },
    { name: 'Headphones', icon: <Headphones className="w-5 h-5 text-pink-400" /> },
    { name: 'Smartwatches', icon: <Watch className="w-5 h-5 text-emerald-400" /> },
    { name: 'Clothing', icon: <Shirt className="w-5 h-5 text-amber-400" /> },
    { name: 'Shoes', icon: <Compass className="w-5 h-5 text-sky-400" /> },
  ];

  return (
    <div className="space-y-16 pb-12">
      
      {/* Hero Section */}
      <section className="relative overflow-hidden pt-12 pb-20 rounded-3xl glass-panel border border-indigo-500/20 my-4 px-4 sm:px-8">
        <div className="absolute top-0 right-0 -mr-20 -mt-20 w-96 h-96 bg-indigo-600/20 rounded-full blur-3xl pointer-events-none"></div>
        <div className="absolute bottom-0 left-0 -ml-20 -mb-20 w-96 h-96 bg-purple-600/20 rounded-full blur-3xl pointer-events-none"></div>

        <div className="relative max-w-4xl mx-auto text-center space-y-6">
          <div className="inline-flex items-center space-x-2 px-4 py-1.5 rounded-full bg-indigo-500/10 border border-indigo-500/30 text-indigo-300 text-xs font-semibold">
            <Sparkles className="w-4 h-4 text-indigo-400 animate-pulse" />
            <span>Next-Generation AI E-Commerce Shopping</span>
          </div>

          <h1 className="text-4xl sm:text-6xl font-extrabold text-white tracking-tight leading-tight">
            Stop Filtering. <br />
            <span className="text-gradient">Just Ask in Plain English.</span>
          </h1>

          <p className="text-slate-300 text-sm sm:text-base max-w-2xl mx-auto leading-relaxed">
            Find the exact product you need by budget, specifications, brand, and purpose. Our AI Assistant understands queries like <span className="text-indigo-300 italic">"I need a laptop for programming under ₹70,000"</span> instantly.
          </p>

          {/* Hero Search Box */}
          <form onSubmit={handleHeroSearch} className="max-w-2xl mx-auto flex items-center p-2 rounded-2xl glass-panel border border-indigo-500/40 shadow-2xl">
            <Search className="w-5 h-5 text-indigo-400 ml-3 mr-2" />
            <input
              type="text"
              placeholder="e.g. 'Show me Samsung phones under 25000 with good camera'..."
              value={heroSearchInput}
              onChange={(e) => setHeroSearchInput(e.target.value)}
              className="flex-1 bg-transparent text-sm text-white placeholder-slate-400 focus:outline-none"
            />
            <button
              type="button"
              onClick={onOpenChat}
              className="px-5 py-3 rounded-xl glow-gradient text-white text-xs font-bold flex items-center space-x-2 shadow-lg shadow-indigo-500/30 hover:scale-105 transition-transform"
            >
              <Sparkles className="w-4 h-4" />
              <span>Ask AI Bot</span>
            </button>
          </form>

          {/* Preset Prompts */}
          <div className="flex flex-wrap justify-center gap-2 pt-2 text-xs text-slate-400">
            <span className="text-slate-500">Try asking:</span>
            <button onClick={onOpenChat} className="hover:text-indigo-300 underline underline-offset-4 decoration-indigo-500/50">"Gaming laptops under 80k"</button>
            <span>•</span>
            <button onClick={onOpenChat} className="hover:text-indigo-300 underline underline-offset-4 decoration-indigo-500/50">"Running shoes below 3000"</button>
            <span>•</span>
            <button onClick={onOpenChat} className="hover:text-indigo-300 underline underline-offset-4 decoration-indigo-500/50">"Smartwatch for fitness"</button>
          </div>
        </div>
      </section>

      {/* Category Navigation Pills */}
      <section className="space-y-4">
        <div className="flex items-center justify-between">
          <h2 className="text-xl font-bold text-white tracking-tight">Explore Top Categories</h2>
          <Link to="/products" className="text-xs text-indigo-400 hover:text-indigo-300 flex items-center space-x-1 font-semibold">
            <span>View All</span>
            <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-6 gap-4">
          {categories.map((cat, idx) => (
            <Link
              key={idx}
              to={`/products?category=${cat.name}`}
              className="p-4 rounded-2xl glass-card text-center flex flex-col items-center justify-center space-y-2 hover:border-indigo-500/50 group transition-all"
            >
              <div className="p-3 rounded-xl bg-slate-900 border border-slate-800 group-hover:scale-110 transition-transform">
                {cat.icon}
              </div>
              <span className="text-xs font-semibold text-slate-200 group-hover:text-indigo-300">{cat.name}</span>
            </Link>
          ))}
        </div>
      </section>

      {/* Featured Recommendations Grid */}
      <section className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-xl font-bold text-white tracking-tight">Highest Rated Recommendations</h2>
            <p className="text-xs text-slate-400">Curated top matches ranked by AI relevance & customer sentiment</p>
          </div>
          <Link to="/products" className="text-xs text-indigo-400 hover:text-indigo-300 flex items-center space-x-1 font-semibold">
            <span>Browse Full Catalog (100+)</span>
            <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>

        {loading ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-6">
            {[...Array(8)].map((_, i) => (
              <div key={i} className="h-80 rounded-2xl bg-slate-900 animate-pulse border border-slate-800"></div>
            ))}
          </div>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-6">
            {featuredProducts.map((product) => (
              <ProductCard key={product.id} product={product} />
            ))}
          </div>
        )}
      </section>

      {/* AI Assistant Teaser Banner */}
      <section className="p-8 rounded-3xl glow-gradient text-white flex flex-col md:flex-row items-center justify-between gap-6 shadow-2xl shadow-indigo-600/30">
        <div className="space-y-2 text-center md:text-left">
          <span className="px-3 py-1 rounded-full bg-white/20 text-xs font-bold uppercase tracking-wider">
            AI Assistant Showcase
          </span>
          <h3 className="text-2xl sm:text-3xl font-extrabold">Have a specific budget or feature requirement?</h3>
          <p className="text-indigo-100 text-xs sm:text-sm max-w-xl">
            Talk to our AI chatbot right now! It handles follow-up queries, side-by-side product comparisons, constraint relaxation, and AI explanations.
          </p>
        </div>

        <button
          onClick={onOpenChat}
          className="px-6 py-3.5 rounded-2xl bg-white text-indigo-900 hover:bg-slate-100 font-extrabold text-sm shadow-xl flex items-center space-x-2 transition-transform hover:scale-105 flex-shrink-0"
        >
          <Sparkles className="w-4 h-4 text-indigo-600" />
          <span>Launch AI Chatbot</span>
        </button>
      </section>

    </div>
  );
};

export default Home;
