import React, { useState } from 'react';
import { api } from '../services/api';
import Link from 'next/link'
import Image from 'next/image'
import logo from '@/public/cgi-causeway-logo-icon.png'

interface HeaderProps {
  onOpenNewClientModal: () => void;
  onOpenNewProjectModal: () => void;
  activeClientName?: string;
  activeProjectName?: string;
  onBackToHome?: () => void;
  isWorkspaceActive?: boolean;
}

export const Header: React.FC<HeaderProps> = ({
  onOpenNewClientModal,
  onOpenNewProjectModal,
  activeClientName,
  activeProjectName,
  onBackToHome,
  isWorkspaceActive = false,
}) => {
  const [user, setUser] = useState(api.getUser());
  const [baseUrl, setBaseUrl] = useState(api.getBaseUrl());
  const [showEditUser, setShowEditUser] = useState(false);

  const handleSaveUser = () => {
    api.setUser(user);
    setShowEditUser(false);
  }

  return (
    <header className="bg-[#0F172A] header-border sticky top-0 z-50 px-6 py-3 flex items-center justify-between">
      {/* Left: Brand / Title */}
      <div className="flex items-center gap-4">
        <div
          className="flex items-center gap-3 cursor-pointer group"
          onClick={onBackToHome}
        >
          <div className="bg-[#EEEEF2] border border-[#DA291C] rounded-full">
            <Link href="/">
              <Image
                src={logo}
                alt="Causeway"
                height={50}
                width={50}
              />
            </Link>
          </div>

          <div>
            <div className="flex items-center gap-2">
              <h1 className="text-xl font-bold tracking-tight text-white group-hover:text-[#FF4D6D] transition-colors">
                CAUSEWAY
              </h1>
              <span className="badge badge-cgi">Requirements AI</span>
            </div>
            <p className="text-xs text-slate-400 font-medium">
              Enterprise Requirements Intelligence Engine
            </p>
          </div>
        </div>

        {/* Workspace Active Indicator / Breadcrumb */}
        {isWorkspaceActive && (
          <div className="hidden md:flex items-center gap-2 pl-4 border-l border-slate-700 text-sm">
            <button 
              onClick={onBackToHome}
              className="text-slate-400 hover:text-white transition-colors flex items-center gap-1 font-medium"
            >
              ← Clients
            </button>
            <span className="text-slate-600">/</span>
            <span className="text-slate-300 font-medium">{activeClientName || 'Client'}</span>
            <span className="text-slate-600">/</span>
            <span className="text-[#FF4D6D] font-semibold">{activeProjectName || 'Project'}</span>
          </div>
        )}
      </div>

      {/* Right: API Base Switcher & Top-Right Action Buttons */}
      <div className="flex items-center gap-3">
        {/* API Base URL Badge / Switcher */}
        <div className="relative">
          <button
            onClick={() => setShowEditUser(!showEditUser)}
            className="text-xs text-slate-400 hover:text-slate-200 bg-slate-800/80 px-2.5 py-1 rounded border border-slate-700 flex items-center gap-1.5 mono"
            title="Click to view/change API Base URL"
          >
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
            <span>{api.getUser()}</span>
          </button>

          {showEditUser && (
            <div className="absolute right-0 mt-2 w-80 bg-slate-900 border border-slate-700 rounded-lg p-3 shadow-2xl z-50">
              <label className="text-xs font-semibold text-slate-300 block mb-1">
                Current User
              </label>
              <input
                type="text"
                value={user}
                onChange={(e) => setUser(e.target.value)}
                className="w-full bg-slate-950 border border-slate-700 rounded px-2.5 py-1.5 text-xs text-slate-200 mono mb-2 focus:outline-none focus:border-[#E31937]"
              />
              <div className="flex justify-end gap-2">
                <button
                  onClick={() => setShowEditUser(false)}
                  className="text-xs text-slate-400 hover:text-slate-200 px-2 py-1"
                >
                  Cancel
                </button>
                <button
                  onClick={handleSaveUser}
                  className="btn-cgi-primary text-xs py-1 px-3"
                >
                  Change User
                </button>
              </div>
            </div>
          )}
        </div>
      </div>
    </header>
  );
};
