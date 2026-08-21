import React, { useState, useEffect, useRef } from 'react';
import { Sparkles, Send, Bot, User, X, RotateCcw, AlertTriangle, Layers, ChevronRight } from 'lucide-react';
import { chatAPI } from '../services/api';
import ChatProductCard from './ChatProductCard';
import ProductComparisonModal from './ProductComparisonModal';

const Chatbot = ({ isOpen, onClose }) => {
  const [messages, setMessages] = useState([
    {
      sender: 'bot',
      message: 'Hello! 👋 I am your AI Shopping Assistant. Tell me what you are looking for in plain language! E.g. *"I need a phone under ₹25,000 with a good camera"*, *"Show gaming laptops under 80000"*, or *"Suggest running shoes below 3000"*',
      products: [],
      filters: null
    }
  ]);
  const [inputQuery, setInputQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [sessionToken, setSessionToken] = useState(localStorage.getItem('chat_session_token') || null);
  const [activeFilters, setActiveFilters] = useState(null);
  
  // Comparison modal state
  const [comparisonModalData, setComparisonModalData] = useState(null);
  const [isComparisonOpen, setIsComparisonOpen] = useState(false);

  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    if (isOpen) {
      scrollToBottom();
    }
  }, [messages, isOpen]);

  const handleSendMessage = async (queryText) => {
    const textToSend = queryText || inputQuery;
    if (!textToSend.trim() || loading) return;

    const userMessageObj = { sender: 'user', message: textToSend };
    setMessages((prev) => [...prev, userMessageObj]);
    setInputQuery('');
    setLoading(true);

    try {
      const res = await chatAPI.sendMessage(textToSend, sessionToken);
      const data = res.data;

      if (data.session_token && data.session_token !== sessionToken) {
        setSessionToken(data.session_token);
        localStorage.setItem('chat_session_token', data.session_token);
      }

      if (data.filters) {
        setActiveFilters(data.filters);
      }

      const botMessageObj = {
        sender: 'bot',
        message: data.message,
        products: data.products || [],
        filters: data.filters,
        intent: data.intent,
        comparison: data.comparison,
        is_relaxed: data.is_relaxed,
        relaxation_message: data.relaxation_message
      };

      setMessages((prev) => [...prev, botMessageObj]);

      // If comparison payload returned, open comparison modal!
      if (data.intent === 'COMPARE' && data.comparison) {
        setComparisonModalData(data.comparison);
        setIsComparisonOpen(true);
      }

    } catch (err) {
      console.error("Chat API Error:", err);
      setMessages((prev) => [
        ...prev,
        {
          sender: 'bot',
          message: 'Oops! I encountered an error searching our catalog. Please try again.',
          products: []
        }
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleClearContext = async () => {
    handleSendMessage('reset filters');
    setActiveFilters(null);
  };

  const quickPrompts = [
    "Gaming laptop under ₹70,000",
    "Samsung phone under ₹25,000",
    "Running shoes below ₹3,000",
    "Smartwatch for fitness",
    "Compare top matches"
  ];

  if (!isOpen) return null;

  return (
    <>
      <div className="fixed bottom-4 right-4 sm:bottom-6 sm:right-6 z-50 w-[calc(100vw-2rem)] sm:w-[460px] h-[640px] max-h-[85vh] glass-panel rounded-3xl shadow-2xl border border-indigo-500/30 flex flex-col overflow-hidden animate-slideUp">
        
        {/* Chat Header */}
        <div className="p-4 border-b border-slate-800 bg-slate-900/90 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <div className="relative">
              <div className="w-10 h-10 rounded-xl glow-gradient flex items-center justify-center shadow-md">
                <Bot className="w-5 h-5 text-white" />
              </div>
              <span className="absolute bottom-0 right-0 w-3 h-3 rounded-full bg-emerald-400 border-2 border-slate-900"></span>
            </div>
            <div>
              <h3 className="font-bold text-sm text-white flex items-center gap-1.5">
                AI Shopping Concierge
                <span className="text-[10px] px-2 py-0.5 rounded-full bg-indigo-500/20 text-indigo-300 border border-indigo-500/30">
                  Context Aware
                </span>
              </h3>
              <p className="text-[11px] text-slate-400">Conversational Product Intelligence</p>
            </div>
          </div>

          <div className="flex items-center space-x-1">
            <button
              onClick={handleClearContext}
              className="p-2 rounded-xl text-slate-400 hover:text-white hover:bg-slate-800 transition-colors"
              title="Reset Conversation Context"
            >
              <RotateCcw className="w-4 h-4" />
            </button>
            <button
              onClick={onClose}
              className="p-2 rounded-xl text-slate-400 hover:text-white hover:bg-slate-800 transition-colors"
            >
              <X className="w-5 h-5" />
            </button>
          </div>
        </div>

        {/* Active Context Filters Bar */}
        {activeFilters && (activeFilters.category || activeFilters.max_price || activeFilters.brand) && (
          <div className="px-4 py-2 bg-indigo-950/40 border-b border-indigo-500/20 flex items-center justify-between text-[11px] text-indigo-300">
            <div className="flex items-center space-x-2 truncate">
              <Layers className="w-3.5 h-3.5 text-indigo-400 flex-shrink-0" />
              <span className="font-bold text-slate-300">Context:</span>
              {activeFilters.category && <span className="px-1.5 py-0.5 rounded bg-indigo-900/60 border border-indigo-500/30">{activeFilters.category}</span>}
              {activeFilters.brand && <span className="px-1.5 py-0.5 rounded bg-indigo-900/60 border border-indigo-500/30">{activeFilters.brand}</span>}
              {activeFilters.max_price && <span className="px-1.5 py-0.5 rounded bg-indigo-900/60 border border-indigo-500/30">Max ₹{activeFilters.max_price.toLocaleString('en-IN')}</span>}
            </div>

            <button
              onClick={handleClearContext}
              className="text-slate-400 hover:text-rose-400 transition-colors ml-2 font-medium"
            >
              Clear
            </button>
          </div>
        )}

        {/* Chat Messages Body */}
        <div className="flex-1 overflow-y-auto p-4 space-y-4">
          {messages.map((msg, index) => (
            <div
              key={index}
              className={`flex flex-col ${msg.sender === 'user' ? 'items-end' : 'items-start'}`}
            >
              {/* Message Bubble */}
              <div
                className={`max-w-[85%] rounded-2xl px-4 py-3 text-xs leading-relaxed ${
                  msg.sender === 'user'
                    ? 'bg-indigo-600 text-white rounded-br-none shadow-md shadow-indigo-600/20'
                    : 'bg-slate-900 border border-slate-800 text-slate-200 rounded-bl-none shadow-md'
                }`}
              >
                {msg.is_relaxed && (
                  <div className="flex items-center space-x-1.5 text-amber-400 font-semibold mb-2 bg-amber-400/10 p-2 rounded-lg border border-amber-400/20">
                    <AlertTriangle className="w-4 h-4 flex-shrink-0" />
                    <span>Relaxed Search Constraints</span>
                  </div>
                )}

                <div className="whitespace-pre-line">{msg.message}</div>
              </div>

              {/* In-Chat Products Cards Carousel */}
              {msg.products && msg.products.length > 0 && (
                <div className="w-full mt-3 overflow-x-auto pb-2 flex space-x-3">
                  {msg.products.map((product) => (
                    <ChatProductCard key={product.id} product={product} />
                  ))}
                </div>
              )}

              {/* Quick Trigger Comparison Button */}
              {msg.products && msg.products.length >= 2 && (
                <button
                  onClick={() => {
                    handleSendMessage('compare the top matches');
                  }}
                  className="mt-2 px-3 py-1.5 rounded-xl bg-purple-600/20 hover:bg-purple-600/40 border border-purple-500/30 text-purple-300 text-[11px] font-semibold flex items-center space-x-1 transition-all"
                >
                  <Sparkles className="w-3.5 h-3.5" />
                  <span>Compare Top {Math.min(msg.products.length, 3)} Items</span>
                </button>
              )}
            </div>
          ))}

          {loading && (
            <div className="flex items-center space-x-2 text-xs text-indigo-400 p-2 bg-slate-900/60 rounded-xl border border-slate-800 w-fit animate-pulse">
              <Bot className="w-4 h-4" />
              <span>Analyzing product database & ranking matches...</span>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        {/* Quick Suggestion Chips */}
        <div className="px-4 py-2 bg-slate-950/60 border-t border-slate-800/60 overflow-x-auto flex space-x-2 no-scrollbar">
          {quickPrompts.map((prompt, i) => (
            <button
              key={i}
              onClick={() => handleSendMessage(prompt)}
              className="flex-shrink-0 px-2.5 py-1 rounded-full bg-slate-900 hover:bg-indigo-600/20 border border-slate-800 hover:border-indigo-500/40 text-[11px] text-slate-300 hover:text-indigo-300 transition-all"
            >
              {prompt}
            </button>
          ))}
        </div>

        {/* Chat Input Bar */}
        <form
          onSubmit={(e) => {
            e.preventDefault();
            handleSendMessage();
          }}
          className="p-3 bg-slate-900 border-t border-slate-800 flex items-center space-x-2"
        >
          <input
            type="text"
            placeholder="Type query: 'laptop under 70k with 16GB RAM'..."
            value={inputQuery}
            onChange={(e) => setInputQuery(e.target.value)}
            className="flex-1 bg-slate-950 border border-slate-800 rounded-xl px-4 py-2.5 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-indigo-500 transition-colors"
          />
          <button
            type="submit"
            disabled={!inputQuery.trim() || loading}
            className="p-2.5 rounded-xl glow-gradient text-white disabled:opacity-50 transition-opacity flex items-center justify-center shadow-md"
          >
            <Send className="w-4 h-4" />
          </button>
        </form>

      </div>

      {/* Comparison Modal */}
      <ProductComparisonModal
        isOpen={isComparisonOpen}
        onClose={() => setIsComparisonOpen(false)}
        comparisonData={comparisonModalData}
      />
    </>
  );
};

export default Chatbot;
