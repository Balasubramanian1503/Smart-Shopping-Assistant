import React from 'react';
import { useAuth } from '../context/AuthContext';
import { User, Mail, Shield, Calendar, LogOut } from 'lucide-react';

const Profile = () => {
  const { user, logout } = useAuth();

  if (!user) return null;

  return (
    <div className="max-w-2xl mx-auto py-8 space-y-6 pb-16">
      <h1 className="text-2xl font-extrabold text-white tracking-tight">User Account Profile</h1>

      <div className="glass-panel p-8 rounded-3xl border border-slate-800 space-y-6">
        
        {/* Avatar Header */}
        <div className="flex items-center space-x-4 border-b border-slate-800 pb-6">
          <div className="w-16 h-16 rounded-2xl glow-gradient flex items-center justify-center text-white font-extrabold text-2xl shadow-xl shadow-indigo-600/30">
            {user.name.charAt(0).toUpperCase()}
          </div>

          <div>
            <h2 className="text-xl font-bold text-white">{user.name}</h2>
            <div className="flex items-center space-x-2 mt-1">
              <span className={`px-2.5 py-0.5 rounded-full text-[11px] font-bold ${
                user.role === 'ADMIN'
                  ? 'bg-amber-400/20 text-amber-300 border border-amber-400/30'
                  : 'bg-indigo-500/20 text-indigo-300 border border-indigo-500/30'
              }`}>
                {user.role} ROLE
              </span>
            </div>
          </div>
        </div>

        {/* User Details Form Grid */}
        <div className="space-y-4 text-xs">
          <div className="p-3 rounded-xl bg-slate-900/60 border border-slate-800 flex items-center space-x-3">
            <User className="w-4 h-4 text-indigo-400" />
            <div>
              <span className="text-[10px] text-slate-500 block">Full Name</span>
              <span className="font-bold text-white text-sm">{user.name}</span>
            </div>
          </div>

          <div className="p-3 rounded-xl bg-slate-900/60 border border-slate-800 flex items-center space-x-3">
            <Mail className="w-4 h-4 text-indigo-400" />
            <div>
              <span className="text-[10px] text-slate-500 block">Email Address</span>
              <span className="font-bold text-white text-sm">{user.email}</span>
            </div>
          </div>

          <div className="p-3 rounded-xl bg-slate-900/60 border border-slate-800 flex items-center space-x-3">
            <Shield className="w-4 h-4 text-indigo-400" />
            <div>
              <span className="text-[10px] text-slate-500 block">Access Control Level</span>
              <span className="font-bold text-white text-sm">{user.role}</span>
            </div>
          </div>

          <div className="p-3 rounded-xl bg-slate-900/60 border border-slate-800 flex items-center space-x-3">
            <Calendar className="w-4 h-4 text-indigo-400" />
            <div>
              <span className="text-[10px] text-slate-500 block">Member Since</span>
              <span className="font-bold text-white text-sm">
                {user.created_at ? new Date(user.created_at).toLocaleDateString('en-IN') : '2026'}
              </span>
            </div>
          </div>
        </div>

        <button
          onClick={logout}
          className="w-full py-3 rounded-xl bg-rose-600/20 hover:bg-rose-600/30 border border-rose-500/30 text-rose-300 text-xs font-bold flex items-center justify-center space-x-2 transition-colors"
        >
          <LogOut className="w-4 h-4" />
          <span>Sign Out of Account</span>
        </button>

      </div>
    </div>
  );
};

export default Profile;
