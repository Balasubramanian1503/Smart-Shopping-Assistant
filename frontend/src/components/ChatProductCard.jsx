import React from 'react';
import { Link } from 'react-router-dom';
import { Star, Heart, ShoppingBag, Sparkles, ExternalLink } from 'lucide-react';
import { useCart } from '../context/CartContext';

const ChatProductCard = ({ product }) => {
  const { addToCart, toggleWishlist, isInWishlist } = useCart();
  const inWishlist = isInWishlist(product.id);

  const matchPct = product.ai_match || 90;
  const discountedPrice = product.discounted_price || product.price;

  const getSpecsList = () => {
    const specs = product.specifications || {};
    const items = [];
    if (specs.ram) items.push(`RAM: ${specs.ram}`);
    if (specs.processor) items.push(`Proc: ${specs.processor}`);
    if (specs.camera) items.push(`Camera: ${specs.camera}`);
    if (specs.battery) items.push(`Battery: ${specs.battery}`);
    if (specs.type) items.push(`Type: ${specs.type}`);
    if (specs.capacity) items.push(`Capacity: ${specs.capacity}`);
    if (specs.display) items.push(`Display: ${specs.display}`);
    return items.slice(0, 3);
  };

  return (
    <div className="w-64 flex-shrink-0 bg-slate-900/90 border border-indigo-500/30 rounded-2xl p-3 flex flex-col justify-between shadow-xl shadow-indigo-950/40 relative group hover:border-indigo-400 transition-all">
      
      {/* Top Header with AI Match Score */}
      <div className="flex items-center justify-between mb-2">
        <div className="flex items-center space-x-1 px-2 py-0.5 rounded-full bg-gradient-to-r from-indigo-500 to-purple-600 text-[11px] font-bold text-white shadow-sm">
          <Sparkles className="w-3 h-3 animate-spin" style={{ animationDuration: '3s' }} />
          <span>AI Match: {matchPct}%</span>
        </div>

        <button
          onClick={() => toggleWishlist(product.id)}
          className={`p-1.5 rounded-full border transition-all ${
            inWishlist
              ? 'bg-rose-500 text-white border-rose-400'
              : 'bg-slate-800 text-slate-400 border-slate-700 hover:text-white'
          }`}
          title="Wishlist"
        >
          <Heart className={`w-3.5 h-3.5 ${inWishlist ? 'fill-white' : ''}`} />
        </button>
      </div>

      {/* Image & Main Info */}
      <div className="flex space-x-3 mb-2.5">
        <img
          src={product.image_url || 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=300'}
          alt={product.name}
          className="w-16 h-16 rounded-xl object-cover border border-slate-800 bg-slate-950"
        />
        <div className="flex-1 min-w-0">
          <span className="text-[10px] font-semibold uppercase text-indigo-400 tracking-wider block">
            {product.brand}
          </span>
          <h4 className="text-xs font-bold text-white truncate leading-snug">
            {product.name}
          </h4>
          <div className="flex items-center space-x-1 text-amber-400 text-xs font-semibold mt-0.5">
            <Star className="w-3 h-3 fill-amber-400" />
            <span>{product.rating}</span>
          </div>
        </div>
      </div>

      {/* Specifications */}
      <div className="bg-slate-950/60 rounded-lg p-2 mb-3 border border-slate-800/60 space-y-1">
        {getSpecsList().map((spec, i) => (
          <div key={i} className="text-[10px] text-slate-300 truncate flex items-center space-x-1">
            <span className="w-1 h-1 rounded-full bg-indigo-400"></span>
            <span>{spec}</span>
          </div>
        ))}
      </div>

      {/* Price */}
      <div className="flex items-baseline justify-between mb-3 px-1">
        <div className="text-sm font-extrabold text-white">
          ₹{discountedPrice.toLocaleString('en-IN')}
        </div>
        {product.discount > 0 && (
          <div className="text-[11px] text-slate-500 line-through">
            ₹{product.price.toLocaleString('en-IN')}
          </div>
        )}
      </div>

      {/* Buttons */}
      <div className="grid grid-cols-2 gap-2">
        <Link
          to={`/products/${product.id}`}
          className="px-2 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-200 text-[11px] font-semibold flex items-center justify-center space-x-1 border border-slate-700 transition-colors"
        >
          <span>View</span>
          <ExternalLink className="w-3 h-3" />
        </Link>

        <button
          onClick={() => addToCart(product.id, 1)}
          className="px-2 py-1.5 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white text-[11px] font-semibold flex items-center justify-center space-x-1 shadow-md shadow-indigo-600/30 transition-colors"
        >
          <ShoppingBag className="w-3 h-3" />
          <span>Add Cart</span>
        </button>
      </div>
    </div>
  );
};

export default ChatProductCard;
