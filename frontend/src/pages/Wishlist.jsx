import React from 'react';
import { useCart } from '../context/CartContext';
import ProductCard from '../components/ProductCard';
import { Heart, ArrowRight } from 'lucide-react';
import { Link } from 'react-router-dom';

const Wishlist = () => {
  const { wishlist } = useCart();

  if (wishlist.length === 0) {
    return (
      <div className="max-w-4xl mx-auto py-20 text-center space-y-4">
        <div className="w-16 h-16 rounded-full bg-slate-900 border border-slate-800 flex items-center justify-center mx-auto text-slate-500">
          <Heart className="w-8 h-8 text-rose-400" />
        </div>
        <h2 className="text-xl font-bold text-white">Your Wishlist is Empty</h2>
        <p className="text-xs text-slate-400 max-w-sm mx-auto">
          Save your favorite laptops, phones, and gear to your personal wishlist!
        </p>
        <Link
          to="/products"
          className="inline-flex items-center space-x-2 px-5 py-2.5 rounded-xl glow-gradient text-white text-xs font-bold shadow-lg"
        >
          <span>Explore Products</span>
          <ArrowRight className="w-4 h-4" />
        </Link>
      </div>
    );
  }

  return (
    <div className="space-y-6 pb-16 max-w-6xl mx-auto">
      <h1 className="text-2xl font-extrabold text-white tracking-tight">Saved Wishlist ({wishlist.length})</h1>

      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-6">
        {wishlist.map((item) => {
          if (!item.product) return null;
          return <ProductCard key={item.id} product={item.product} />;
        })}
      </div>
    </div>
  );
};

export default Wishlist;
