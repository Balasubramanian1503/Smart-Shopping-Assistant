import React from 'react';
import { Sparkles, ShieldCheck, Truck, Headphones, Heart } from 'lucide-react';

const Footer = () => {
  return (
    <footer className="mt-20 border-t border-slate-800/80 bg-slate-950/80 backdrop-blur-md">
      {/* Feature Value Props */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 border-b border-slate-800/60 grid grid-cols-1 md:grid-cols-4 gap-6 text-center md:text-left">
        <div className="flex items-center space-x-4 justify-center md:justify-start">
          <div className="w-12 h-12 rounded-xl bg-indigo-500/10 border border-indigo-500/20 flex items-center justify-center text-indigo-400">
            <Sparkles className="w-6 h-6" />
          </div>
          <div>
            <h4 className="text-sm font-semibold text-white">AI Natural Search</h4>
            <p className="text-xs text-slate-400">Search by specs & budget in plain text</p>
          </div>
        </div>

        <div className="flex items-center space-x-4 justify-center md:justify-start">
          <div className="w-12 h-12 rounded-xl bg-emerald-500/10 border border-emerald-500/20 flex items-center justify-center text-emerald-400">
            <ShieldCheck className="w-6 h-6" />
          </div>
          <div>
            <h4 className="text-sm font-semibold text-white">Authentic Seed Catalog</h4>
            <p className="text-xs text-slate-400">Verified products & realistic specs</p>
          </div>
        </div>

        <div className="flex items-center space-x-4 justify-center md:justify-start">
          <div className="w-12 h-12 rounded-xl bg-purple-500/10 border border-purple-500/20 flex items-center justify-center text-purple-400">
            <Truck className="w-6 h-6" />
          </div>
          <div>
            <h4 className="text-sm font-semibold text-white">Instant Fulfillment</h4>
            <p className="text-xs text-slate-400">Track orders in real-time</p>
          </div>
        </div>

        <div className="flex items-center space-x-4 justify-center md:justify-start">
          <div className="w-12 h-12 rounded-xl bg-amber-500/10 border border-amber-500/20 flex items-center justify-center text-amber-400">
            <Headphones className="w-6 h-6" />
          </div>
          <div>
            <h4 className="text-sm font-semibold text-white">24/7 AI Concierge</h4>
            <p className="text-xs text-slate-400">Contextual product assistance</p>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 flex flex-col md:flex-row items-center justify-between gap-4">
        <div className="text-xs text-slate-400 text-center md:text-left">
          <p className="font-medium text-slate-300">© 2026 SmartShop AI — College Final Year Project Demonstration</p>
          <p className="mt-1 text-slate-500">Built with React, Flask REST API, NLP Engine & SQLite/MySQL DB</p>
        </div>

        <div className="flex items-center space-x-6 text-xs text-slate-400">
          <span className="hover:text-slate-200 cursor-pointer">Privacy Policy</span>
          <span className="hover:text-slate-200 cursor-pointer">Terms of Service</span>
          <span className="hover:text-slate-200 cursor-pointer">API Docs</span>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
