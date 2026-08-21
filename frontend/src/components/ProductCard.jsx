import React from 'react';
import { Link } from 'react-router-dom';
import { Star, Heart, ShoppingBag, Check } from 'lucide-react';
import { useCart } from '../context/CartContext';

const ProductCard = ({ product }) => {
  const { addToCart, toggleWishlist, isInWishlist } = useCart();
  const inWishlist = isInWishlist(product.id);

  const discountedPrice = product.discounted_price || product.price;

  const getSpecBadges = () => {
    const specs = product.specifications || {};
    const badges = [];
    if (specs.ram) badges.push(specs.ram);
    if (specs.processor) badges.push(specs.processor);
    if (specs.camera) badges.push(specs.camera);
    if (specs.battery) badges.push(specs.battery);
    if (specs.type) badges.push(specs.type);
    if (specs.capacity) badges.push(specs.capacity);
    return badges.slice(0, 2);
  };

  return (
    <div className="group glass-card rounded-2xl overflow-hidden flex flex-col transition-all duration-300 hover:-translate-y-1">
      {/* Product Image Container */}
      <div className="relative aspect-square overflow-hidden bg-slate-900">
        <img
          src={product.image_url || 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500'}
          alt={product.name}
          className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
          loading="lazy"
        />
        
        {/* Discount Badge */}
        {product.discount > 0 && (
          <span className="absolute top-3 left-3 bg-rose-600/90 text-white text-[11px] font-bold px-2.5 py-1 rounded-full backdrop-blur-md shadow-md">
            {product.discount}% OFF
          </span>
        )}

        {/* Wishlist Button */}
        <button
          onClick={(e) => {
            e.preventDefault();
            toggleWishlist(product.id);
          }}
          className={`absolute top-3 right-3 p-2 rounded-full backdrop-blur-md border transition-all ${
            inWishlist
              ? 'bg-rose-500 text-white border-rose-400 shadow-lg shadow-rose-500/30'
              : 'bg-slate-900/60 text-slate-300 border-white/10 hover:bg-slate-800 hover:text-white'
          }`}
          title="Toggle Wishlist"
        >
          <Heart className={`w-4 h-4 ${inWishlist ? 'fill-white' : ''}`} />
        </button>

        {/* Brand Label */}
        <div className="absolute bottom-3 left-3 bg-slate-950/80 backdrop-blur-md border border-white/10 px-2.5 py-0.5 rounded-lg text-[10px] font-semibold text-slate-300 uppercase tracking-wider">
          {product.brand}
        </div>
      </div>

      {/* Product Details */}
      <div className="p-4 flex-1 flex flex-col justify-between">
        <div>
          {/* Category & Rating */}
          <div className="flex items-center justify-between text-xs text-slate-400 mb-1.5">
            <span className="truncate max-w-[120px]">{product.category}</span>
            <div className="flex items-center space-x-1 text-amber-400 font-semibold bg-amber-400/10 px-2 py-0.5 rounded border border-amber-400/20">
              <Star className="w-3.5 h-3.5 fill-amber-400" />
              <span>{product.rating}</span>
            </div>
          </div>

          {/* Title */}
          <Link to={`/products/${product.id}`} className="block group-hover:text-indigo-400 transition-colors">
            <h3 className="text-sm font-semibold text-white line-clamp-2 leading-snug">
              {product.name}
            </h3>
          </Link>

          {/* Key Specs Badges */}
          {getSpecBadges().length > 0 && (
            <div className="flex flex-wrap gap-1.5 mt-2.5">
              {getSpecBadges().map((badge, idx) => (
                <span key={idx} className="text-[10px] bg-slate-800/80 border border-slate-700 text-slate-300 px-2 py-0.5 rounded">
                  {badge}
                </span>
              ))}
            </div>
          )}
        </div>

        {/* Price & Action */}
        <div className="mt-4 pt-3 border-t border-slate-800/60 flex items-center justify-between">
          <div>
            <div className="text-lg font-bold text-white tracking-tight">
              ₹{discountedPrice.toLocaleString('en-IN')}
            </div>
            {product.discount > 0 && (
              <div className="text-xs text-slate-500 line-through">
                ₹{product.price.toLocaleString('en-IN')}
              </div>
            )}
          </div>

          <button
            onClick={() => addToCart(product.id, 1)}
            className="px-3 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold flex items-center space-x-1.5 shadow-md shadow-indigo-600/20 transition-all hover:scale-105 active:scale-95"
          >
            <ShoppingBag className="w-3.5 h-3.5" />
            <span>Add</span>
          </button>
        </div>
      </div>
    </div>
  );
};

export default ProductCard;
