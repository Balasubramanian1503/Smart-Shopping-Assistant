import React from 'react';
import { X, Trophy, CheckCircle2, XCircle, Sparkles } from 'lucide-react';
import { useCart } from '../context/CartContext';

const ProductComparisonModal = ({ isOpen, onClose, comparisonData }) => {
  const { addToCart } = useCart();

  if (!isOpen || !comparisonData) return null;

  const { products, comparison_table, analysis, winner_id, recommendation } = comparisonData;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/80 backdrop-blur-md animate-fadeIn">
      <div className="relative w-full max-w-4xl max-h-[90vh] bg-slate-900 border border-indigo-500/30 rounded-2xl shadow-2xl overflow-hidden flex flex-col">
        
        {/* Header */}
        <div className="p-4 sm:p-6 border-b border-slate-800 flex items-center justify-between glow-gradient">
          <div className="flex items-center space-x-3">
            <div className="p-2 rounded-xl bg-white/10 backdrop-blur-md">
              <Sparkles className="w-6 h-6 text-white" />
            </div>
            <div>
              <h3 className="text-lg font-bold text-white">AI Product Comparison Matrix</h3>
              <p className="text-xs text-indigo-100">Side-by-side feature comparison & intelligent recommendation</p>
            </div>
          </div>

          <button
            onClick={onClose}
            className="p-2 rounded-xl bg-white/10 hover:bg-white/20 text-white transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Content Scrollable */}
        <div className="p-4 sm:p-6 overflow-y-auto space-y-6">

          {/* Winner Banner */}
          {recommendation && (
            <div className="p-4 rounded-xl bg-indigo-950/60 border border-indigo-500/40 flex items-start space-x-3 text-sm text-indigo-200">
              <Trophy className="w-5 h-5 text-amber-400 flex-shrink-0 mt-0.5" />
              <div>
                <span className="font-bold text-white block mb-1">AI Recommendation Winner</span>
                <span>{recommendation}</span>
              </div>
            </div>
          )}

          {/* Side by side product cards */}
          <div className={`grid grid-cols-2 md:grid-cols-${Math.min(products.length, 3)} gap-4`}>
            {products.map((p) => {
              const isWinner = p.id === winner_id;
              return (
                <div
                  key={p.id}
                  className={`p-4 rounded-xl border flex flex-col justify-between ${
                    isWinner
                      ? 'bg-indigo-900/30 border-indigo-500/80 shadow-lg shadow-indigo-500/20'
                      : 'bg-slate-950/60 border-slate-800'
                  }`}
                >
                  <div>
                    {isWinner && (
                      <span className="inline-flex items-center space-x-1 px-2.5 py-0.5 rounded-full bg-amber-400 text-slate-950 text-[10px] font-extrabold uppercase mb-2">
                        <Trophy className="w-3 h-3" />
                        <span>Best Pick</span>
                      </span>
                    )}
                    <img
                      src={p.image_url}
                      alt={p.name}
                      className="w-full h-32 object-cover rounded-lg mb-3 border border-slate-800"
                    />
                    <h4 className="font-bold text-sm text-white line-clamp-2">{p.name}</h4>
                    <p className="text-xs text-indigo-400 font-semibold mt-1">₹{p.price.toLocaleString('en-IN')}</p>
                  </div>

                  <button
                    onClick={() => addToCart(p.id, 1)}
                    className="mt-3 w-full py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold shadow-md transition-colors"
                  >
                    Add to Cart
                  </button>
                </div>
              );
            })}
          </div>

          {/* Spec Comparison Table */}
          <div className="border border-slate-800 rounded-xl overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead className="bg-slate-950 text-slate-400 uppercase text-[10px] tracking-wider border-b border-slate-800">
                <tr>
                  <th className="p-3">Specification</th>
                  {products.map((p) => (
                    <th key={p.id} className="p-3">{p.name}</th>
                  ))}
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/60 text-slate-300">
                {comparison_table.map((row, idx) => (
                  <tr key={idx} className={idx % 2 === 0 ? 'bg-slate-900/40' : 'bg-slate-950/40'}>
                    <td className="p-3 font-semibold text-slate-200">{row.attribute}</td>
                    {products.map((p) => (
                      <td key={p.id} className="p-3 font-mono">{row.values[p.id] || 'N/A'}</td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {/* Advantages & Disadvantages */}
          {analysis && (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {products.map((p) => {
                const itemAnalysis = analysis[p.id];
                if (!itemAnalysis) return null;
                return (
                  <div key={p.id} className="p-4 rounded-xl bg-slate-950/60 border border-slate-800 space-y-3">
                    <h5 className="font-bold text-sm text-white border-b border-slate-800 pb-2">{p.name} Analysis</h5>
                    
                    {/* Advantages */}
                    <div>
                      <span className="text-[11px] font-semibold text-emerald-400 uppercase tracking-wider block mb-1">Advantages</span>
                      <ul className="space-y-1">
                        {itemAnalysis.advantages.map((adv, i) => (
                          <li key={i} className="text-xs text-slate-300 flex items-start space-x-1.5">
                            <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400 flex-shrink-0 mt-0.5" />
                            <span>{adv}</span>
                          </li>
                        ))}
                      </ul>
                    </div>

                    {/* Disadvantages */}
                    <div>
                      <span className="text-[11px] font-semibold text-rose-400 uppercase tracking-wider block mb-1">Disadvantages</span>
                      <ul className="space-y-1">
                        {itemAnalysis.disadvantages.map((dis, i) => (
                          <li key={i} className="text-xs text-slate-300 flex items-start space-x-1.5">
                            <XCircle className="w-3.5 h-3.5 text-rose-400 flex-shrink-0 mt-0.5" />
                            <span>{dis}</span>
                          </li>
                        ))}
                      </ul>
                    </div>
                  </div>
                );
              })}
            </div>
          )}

        </div>

      </div>
    </div>
  );
};

export default ProductComparisonModal;
