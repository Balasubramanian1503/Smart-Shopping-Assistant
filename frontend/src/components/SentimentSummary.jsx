import React from 'react';
import { ThumbsUp, Minus, ThumbsDown, Sparkles } from 'lucide-react';

const SentimentSummary = ({ summary }) => {
  if (!summary || summary.total_reviews === 0) {
    return (
      <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 text-xs text-slate-400">
        No review sentiment data available yet for this item.
      </div>
    );
  }

  const { positive_pct, neutral_pct, negative_pct, overall_sentiment, total_reviews } = summary;

  return (
    <div className="p-5 rounded-2xl glass-panel border border-indigo-500/20 space-y-4">
      <div className="flex items-center justify-between">
        <div className="flex items-center space-x-2">
          <Sparkles className="w-4 h-4 text-indigo-400" />
          <h4 className="text-sm font-bold text-white">NLP Review Sentiment Analysis</h4>
        </div>
        <span className="px-2.5 py-1 rounded-full bg-indigo-500/20 text-indigo-300 border border-indigo-500/30 text-xs font-semibold">
          {overall_sentiment}
        </span>
      </div>

      <p className="text-xs text-slate-400">
        Based on natural language processing of {total_reviews} verified customer reviews:
      </p>

      {/* Progress Bar Breakdown */}
      <div className="h-3 w-full rounded-full bg-slate-900 overflow-hidden flex">
        <div style={{ width: `${positive_pct}%` }} className="bg-emerald-500 transition-all" title={`Positive: ${positive_pct}%`} />
        <div style={{ width: `${neutral_pct}%` }} className="bg-amber-500 transition-all" title={`Neutral: ${neutral_pct}%`} />
        <div style={{ width: `${negative_pct}%` }} className="bg-rose-500 transition-all" title={`Negative: ${negative_pct}%`} />
      </div>

      {/* Metrics Row */}
      <div className="grid grid-cols-3 gap-3 text-center">
        <div className="p-2 rounded-xl bg-emerald-950/40 border border-emerald-500/20">
          <div className="flex items-center justify-center space-x-1 text-emerald-400 font-bold text-sm">
            <ThumbsUp className="w-3.5 h-3.5" />
            <span>{positive_pct}%</span>
          </div>
          <span className="text-[10px] text-slate-400">Positive</span>
        </div>

        <div className="p-2 rounded-xl bg-amber-950/40 border border-amber-500/20">
          <div className="flex items-center justify-center space-x-1 text-amber-400 font-bold text-sm">
            <Minus className="w-3.5 h-3.5" />
            <span>{neutral_pct}%</span>
          </div>
          <span className="text-[10px] text-slate-400">Neutral</span>
        </div>

        <div className="p-2 rounded-xl bg-rose-950/40 border border-rose-500/20">
          <div className="flex items-center justify-center space-x-1 text-rose-400 font-bold text-sm">
            <ThumbsDown className="w-3.5 h-3.5" />
            <span>{negative_pct}%</span>
          </div>
          <span className="text-[10px] text-slate-400">Negative</span>
        </div>
      </div>
    </div>
  );
};

export default SentimentSummary;
