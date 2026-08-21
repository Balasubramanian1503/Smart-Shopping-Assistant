import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { productsAPI, reviewsAPI } from '../services/api';
import { useCart } from '../context/CartContext';
import SentimentSummary from '../components/SentimentSummary';
import { Star, Heart, ShoppingBag, ArrowLeft, Check, ShieldCheck, Truck, Sparkles, MessageSquare } from 'lucide-react';

const ProductDetails = () => {
  const { id } = useParams();
  const { addToCart, toggleWishlist, isInWishlist } = useCart();

  const [product, setProduct] = useState(null);
  const [loading, setLoading] = useState(true);
  const [quantity, setQuantity] = useState(1);

  // Review submission state
  const [reviewRating, setReviewRating] = useState(5);
  const [reviewComment, setReviewComment] = useState('');
  const [submittingReview, setSubmittingReview] = useState(false);

  const fetchProductDetail = async () => {
    try {
      const res = await productsAPI.getProductDetail(id);
      setProduct(res.data);
    } catch (err) {
      console.error("Product detail error:", err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchProductDetail();
  }, [id]);

  const handleReviewSubmit = async (e) => {
    e.preventDefault();
    if (!reviewComment.trim() || submittingReview) return;

    setSubmittingReview(true);
    try {
      await reviewsAPI.addReview(id, reviewRating, reviewComment);
      setReviewComment('');
      await fetchProductDetail();
    } catch (err) {
      console.error("Review submission error:", err);
    } finally {
      setSubmittingReview(false);
    }
  };

  if (loading) {
    return (
      <div className="max-w-6xl mx-auto py-20 text-center text-slate-400 animate-pulse">
        Loading product details...
      </div>
    );
  }

  if (!product) {
    return (
      <div className="max-w-6xl mx-auto py-20 text-center space-y-4">
        <h2 className="text-xl font-bold text-white">Product Not Found</h2>
        <Link to="/products" className="text-xs text-indigo-400 underline">Back to Catalog</Link>
      </div>
    );
  }

  const inWishlist = isInWishlist(product.id);
  const discountedPrice = product.discounted_price || product.price;
  const specs = product.specifications || {};

  return (
    <div className="max-w-6xl mx-auto space-y-12 pb-16">
      
      {/* Back Button */}
      <Link to="/products" className="inline-flex items-center space-x-2 text-xs text-slate-400 hover:text-white transition-colors">
        <ArrowLeft className="w-4 h-4" />
        <span>Back to Products</span>
      </Link>

      {/* Main Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-10">
        
        {/* Product Image */}
        <div className="relative aspect-square rounded-3xl overflow-hidden glass-panel border border-slate-800 bg-slate-900 flex items-center justify-center p-6">
          <img
            src={product.image_url || 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800'}
            alt={product.name}
            className="w-full h-full object-cover rounded-2xl"
          />

          {product.discount > 0 && (
            <span className="absolute top-4 left-4 bg-rose-600 text-white text-xs font-extrabold px-3 py-1 rounded-full shadow-lg">
              {product.discount}% OFF
            </span>
          )}
        </div>

        {/* Product Info Column */}
        <div className="space-y-6 flex flex-col justify-between">
          <div className="space-y-3">
            <span className="text-xs font-bold uppercase tracking-wider text-indigo-400 bg-indigo-500/10 px-3 py-1 rounded-lg border border-indigo-500/20">
              {product.brand} • {product.category}
            </span>

            <h1 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">
              {product.name}
            </h1>

            {/* Rating */}
            <div className="flex items-center space-x-2 text-sm">
              <div className="flex items-center text-amber-400 font-bold bg-amber-400/10 px-2.5 py-0.5 rounded border border-amber-400/20">
                <Star className="w-4 h-4 fill-amber-400 mr-1" />
                <span>{product.rating} / 5.0</span>
              </div>
              <span className="text-slate-400 text-xs">({product.reviews?.length || 0} customer reviews)</span>
            </div>

            {/* Price */}
            <div className="flex items-baseline space-x-3 pt-2">
              <span className="text-3xl font-extrabold text-white tracking-tight">
                ₹{discountedPrice.toLocaleString('en-IN')}
              </span>
              {product.discount > 0 && (
                <span className="text-base text-slate-500 line-through">
                  ₹{product.price.toLocaleString('en-IN')}
                </span>
              )}
            </div>

            {/* Description */}
            <p className="text-xs sm:text-sm text-slate-300 leading-relaxed pt-2">
              {product.description}
            </p>
          </div>

          {/* Action Area */}
          <div className="space-y-4 pt-4 border-t border-slate-800">
            <div className="flex items-center space-x-4">
              {/* Quantity Counter */}
              <div className="flex items-center border border-slate-800 rounded-xl bg-slate-900 px-3 py-2 space-x-3">
                <button
                  onClick={() => setQuantity(Math.max(1, quantity - 1))}
                  className="text-slate-400 hover:text-white font-bold"
                >
                  -
                </button>
                <span className="text-xs font-bold text-white">{quantity}</span>
                <button
                  onClick={() => setQuantity(quantity + 1)}
                  className="text-slate-400 hover:text-white font-bold"
                >
                  +
                </button>
              </div>

              {/* Add to Cart */}
              <button
                onClick={() => addToCart(product.id, quantity)}
                className="flex-1 py-3 px-6 rounded-xl glow-gradient text-white text-xs font-bold flex items-center justify-center space-x-2 shadow-lg shadow-indigo-600/30 hover:scale-[1.02] transition-transform"
              >
                <ShoppingBag className="w-4 h-4" />
                <span>Add to Shopping Cart</span>
              </button>

              {/* Wishlist Button */}
              <button
                onClick={() => toggleWishlist(product.id)}
                className={`p-3 rounded-xl border transition-all ${
                  inWishlist
                    ? 'bg-rose-500 text-white border-rose-400 shadow-lg'
                    : 'bg-slate-900 text-slate-300 border-slate-800 hover:bg-slate-800'
                }`}
              >
                <Heart className={`w-5 h-5 ${inWishlist ? 'fill-white' : ''}`} />
              </button>
            </div>

            <div className="flex items-center justify-between text-xs text-slate-400 pt-2">
              <span className="flex items-center space-x-1"><Truck className="w-3.5 h-3.5 text-indigo-400" /><span>Free Express Shipping</span></span>
              <span className="flex items-center space-x-1"><ShieldCheck className="w-3.5 h-3.5 text-emerald-400" /><span>1 Year Warranty</span></span>
              <span>Stock: <strong className="text-slate-200">{product.stock} units</strong></span>
            </div>
          </div>
        </div>

      </div>

      {/* Specifications Breakdown */}
      {Object.keys(specs).length > 0 && (
        <section className="space-y-4 glass-panel p-6 rounded-3xl border border-slate-800">
          <h3 className="text-lg font-bold text-white tracking-tight flex items-center space-x-2">
            <Sparkles className="w-5 h-5 text-indigo-400" />
            <span>Technical Specifications</span>
          </h3>

          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-4">
            {Object.entries(specs).map(([key, val], idx) => (
              <div key={idx} className="p-3 rounded-xl bg-slate-900/60 border border-slate-800/80">
                <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider block">{key}</span>
                <span className="text-sm font-bold text-white mt-0.5 block">{String(val)}</span>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* Reviews & Sentiment Analysis */}
      <section className="space-y-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          
          {/* Left: Sentiment Visualizer */}
          <div className="md:col-span-1">
            <SentimentSummary summary={product.sentiment_summary} />
          </div>

          {/* Right: Submit Review & Reviews List */}
          <div className="md:col-span-2 space-y-6">
            
            {/* Submit Review Form */}
            <form onSubmit={handleReviewSubmit} className="glass-panel p-5 rounded-2xl border border-slate-800 space-y-3">
              <h4 className="text-sm font-bold text-white flex items-center space-x-2">
                <MessageSquare className="w-4 h-4 text-indigo-400" />
                <span>Write a Product Review</span>
              </h4>

              <div className="flex items-center space-x-2">
                <span className="text-xs text-slate-300">Rating:</span>
                {[1, 2, 3, 4, 5].map((star) => (
                  <button
                    key={star}
                    type="button"
                    onClick={() => setReviewRating(star)}
                    className="p-1"
                  >
                    <Star className={`w-4 h-4 ${star <= reviewRating ? 'fill-amber-400 text-amber-400' : 'text-slate-600'}`} />
                  </button>
                ))}
              </div>

              <textarea
                placeholder="Share your experience (e.g. 'Great laptop, super fast performance...')"
                value={reviewComment}
                onChange={(e) => setReviewComment(e.target.value)}
                className="w-full bg-slate-950 border border-slate-800 rounded-xl p-3 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-indigo-500 h-24"
              />

              <button
                type="submit"
                disabled={submittingReview || !reviewComment.trim()}
                className="px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold shadow-md disabled:opacity-50"
              >
                Submit Review with Sentiment Analysis
              </button>
            </form>

            {/* Existing Reviews List */}
            <div className="space-y-3">
              <h4 className="text-sm font-bold text-white">Customer Reviews ({product.reviews?.length || 0})</h4>

              {(!product.reviews || product.reviews.length === 0) ? (
                <p className="text-xs text-slate-400 italic">No customer reviews written yet for this product.</p>
              ) : (
                product.reviews.map((rev) => (
                  <div key={rev.id} className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1.5">
                    <div className="flex items-center justify-between">
                      <div className="flex items-center space-x-2">
                        <span className="text-xs font-bold text-white">{rev.user_name}</span>
                        <div className="flex items-center text-amber-400 text-xs">
                          <Star className="w-3 h-3 fill-amber-400 mr-0.5" />
                          <span>{rev.rating}</span>
                        </div>
                      </div>

                      <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full ${
                        rev.sentiment === 'Positive' ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/30' :
                        rev.sentiment === 'Negative' ? 'bg-rose-500/20 text-rose-300 border border-rose-500/30' :
                        'bg-amber-500/20 text-amber-300 border border-amber-500/30'
                      }`}>
                        NLP Sentiment: {rev.sentiment}
                      </span>
                    </div>

                    <p className="text-xs text-slate-300 leading-relaxed">{rev.comment}</p>
                  </div>
                ))
              )}
            </div>

          </div>
        </div>
      </section>

    </div>
  );
};

export default ProductDetails;
