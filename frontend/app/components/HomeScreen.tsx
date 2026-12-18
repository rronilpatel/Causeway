import React, { useState } from 'react';
import { Client, Project } from '../services/api';
import { ViewTextModal } from './ViewTextModal';

interface HomeScreenProps {
  clients: Client[];
  selectedClient: Client | null;
  projects: Project[];
  onSelectClient: (client: Client) => void;
  onSelectProject: (project: Project) => void;
  onOpenNewClientModal: () => void;
  onOpenEditClientModal: (client: Client) => void;
  onOpenNewProjectModal: () => void;
  onOpenEditProjectModal: (project: Project) => void;
  onDeleteProject: (project: Project) => void;
  onDeleteClient: (clientId: string) => void;
  loadingClients: boolean;
  loadingProjects: boolean;
}

export const HomeScreen: React.FC<HomeScreenProps> = ({
  clients,
  selectedClient,
  projects,
  onSelectClient,
  onSelectProject,
  onOpenNewClientModal,
  onOpenEditClientModal,
  onOpenNewProjectModal,
  onOpenEditProjectModal,
  onDeleteProject,
  onDeleteClient,
  loadingClients,
  loadingProjects,
}) => {
  const [modalData, setModalData] = useState<{ title: string; subtitle?: string; content: string } | null>(null);

  return (
    <div className="w-full mx-auto p-6 space-y-6">
      {/* Sub-header Banner */}
      <div className="cgi-card p-6 bg-gradient-to-r from-slate-900 via-slate-900 to-[#1E1118] border-l-4 border-l-[#E31937] shadow-xl">
        <div>
          <h2 className="text-2xl font-bold text-white tracking-tight">
            Requirements Intelligence Management
          </h2>
          <p className="text-xs text-slate-400 mt-1">
            Select a client organization to manage projects, ingest documentation, and run phase-gated requirement checks.
          </p>
        </div>
      </div>

      {/* Grid Layout: Columns 1-5 (Clients), 6-7 (Empty Spacer), 8-12 (Projects) */}
      <div className="grid grid-cols-12 gap-6 items-start">
        
        {/* ── COLUMNS 1–5: CLIENTS CONTAINER ── */}
        <div className="col-span-6 cgi-card p-6 rounded-2xl bg-gradient-to-b from-[#0F172A] to-[#0B101D] border border-slate-800 shadow-2xl flex flex-col min-h-[500px]">
          {/* Container Header */}
          <div className="flex items-center justify-between pb-4 mb-4 border-b border-slate-800">
            <div className="flex items-center gap-2.5">
              <span className="w-2.5 h-2.5 rounded-full bg-[#E31937] shrink-0"></span>
              <div>
                <div className="flex items-center gap-2">
                  <h3 className="text-sm font-bold text-white uppercase tracking-wider">
                    Client Organizations
                  </h3>
                  <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-bold bg-[#E31937]/20 text-red-300 border border-[#E31937]/40 shadow-sm shrink-0">
                    {clients.length} {clients.length === 1 ? 'Client' : 'Clients'}
                  </span>
                </div>
                <p className="text-[11px] text-slate-400 mt-0.5">Select client to view projects</p>
              </div>
            </div>
            <button
              onClick={onOpenNewClientModal}
              className="btn-cgi-secondary text-xs py-1.5 px-3 shrink-0"
            >
              + New Client
            </button>
          </div>

          {/* Container Content */}
          <div className="flex-1 space-y-3">
            {loadingClients ? (
              <div className="space-y-3">
                {[1, 2, 3].map((i) => (
                  <div key={i} className="cgi-card p-4 animate-pulse h-20 bg-slate-800/40"></div>
                ))}
              </div>
            ) : clients.length === 0 ? (
              <div className="cgi-card p-8 text-center space-y-3 my-auto">
                <p className="text-sm text-slate-400">No clients registered yet.</p>
                <button onClick={onOpenNewClientModal} className="btn-cgi-secondary text-xs">
                  Create First Client
                </button>
              </div>
            ) : (
              clients.map((client) => {
                const isSelected = selectedClient?.client_id === client.client_id;
                return (
                  <div
                    key={client.client_id}
                    onClick={() => onSelectClient(client)}
                    className={`cgi-card p-2.5 sm:p-3 cursor-pointer transition-all rounded-xl relative group flex flex-col justify-between min-h-[88px] ${
                      isSelected ? 'cgi-card-active' : 'hover:border-slate-600 bg-slate-900/60'
                    }`}
                  >
                    {/* Top Row: Full Wrapped Client Name & Delete Button */}
                    <div className="flex items-start justify-between min-w-0 pr-5">
                      <h4
                        className={`font-bold text-xs leading-tight break-words whitespace-normal ${
                          isSelected ? 'text-white' : 'text-slate-200'
                        }`}
                      >
                        {client.name}
                      </h4>

                      <div className="opacity-0 group-hover:opacity-100 transition-opacity absolute top-2 right-2 flex items-center gap-1">
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            onOpenEditClientModal(client);
                          }}
                          className="text-slate-500 hover:text-[#FF4D6D] text-xs p-0.5"
                          title="Edit client"
                        >
                          ✏️
                        </button>
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            onDeleteClient(client.client_id);
                          }}
                          className="text-slate-500 hover:text-red-400 text-xs p-0.5"
                          title="Delete client"
                        >
                          🗑️
                        </button>
                      </div>
                    </div>

                    {/* Bottom Row: Template Info & Selected/Project Count Oval Badge */}
                    <div className="flex items-center justify-between text-[11px] text-slate-400 pt-1 border-t border-slate-800/60 mt-auto">
                      <span>
                        Template: <code className="text-[#FF4D6D] font-mono">{client.output_style_template}</code>
                      </span>

                      {isSelected ? (
                        <span className="inline-flex items-center gap-1.5 px-2 py-0.5 rounded-full text-[10px] font-mono font-bold bg-slate-800 text-amber-300 border border-amber-500/40 shadow-sm shrink-0">
                          <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse"></span>
                          {projects.length} {projects.length === 1 ? 'project' : 'projects'}
                        </span>
                      ) : (
                        <span className="text-[10px] text-slate-500 font-mono shrink-0">Select →</span>
                      )}
                    </div>
                  </div>
                );
              })
            )}
          </div>
        </div>

        {/* ── COLUMNS 8–12: PROJECTS CONTAINER ── */}
        <div className="col-span-6 cgi-card p-6 rounded-2xl bg-gradient-to-b from-[#0F172A] to-[#0B101D] border border-slate-800 shadow-2xl flex flex-col min-h-[500px]">
          {/* Container Header */}
          <div className="flex items-start justify-between pb-4 mb-4 border-b border-slate-800">
            <div className="flex items-start gap-2.5 flex-1 pr-2 min-w-0">
              <span className="w-2.5 h-2.5 rounded-full bg-emerald-400 shrink-0 mt-1"></span>
              <div className="flex-1 min-w-0">
                <div className="flex items-center gap-2 flex-wrap">
                  <h3 className="text-sm font-bold text-white uppercase tracking-wider leading-snug break-words">
                    Projects for <span className="text-[#FF4D6D]">{selectedClient ? selectedClient.name : 'Client'}</span>
                  </h3>
                  {selectedClient && (
                    <span className="px-2.5 py-0.5 rounded-full text-xs font-mono font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 shadow-sm shrink-0">
                      {projects.length} {projects.length === 1 ? 'Project' : 'Projects'}
                    </span>
                  )}
                </div>
                <p className="text-[11px] text-slate-400 mt-1">Click project to open discovery workspace</p>
              </div>
            </div>

            {selectedClient && (
              <button
                onClick={onOpenNewProjectModal}
                className="btn-cgi-secondary text-xs py-1.5 px-3 shrink-0"
              >
                + New Project
              </button>
            )}
          </div>

          {/* Container Content */}
          <div className="flex-1 space-y-3">
            {!selectedClient ? (
              <div className="cgi-card p-8 text-center text-slate-400 my-auto">
                Select a client on the left container to view its projects.
              </div>
            ) : loadingProjects ? (
              <div className="space-y-3">
                {[1, 2].map((i) => (
                  <div key={i} className="cgi-card p-6 animate-pulse h-32 bg-slate-800/40"></div>
                ))}
              </div>
            ) : projects.length === 0 ? (
              <div className="cgi-card p-8 text-center space-y-3 my-auto">
                <p className="text-sm text-slate-400">No projects found for {selectedClient.name}.</p>
                <button onClick={onOpenNewProjectModal} className="btn-cgi-secondary text-xs">
                  + Create First Project
                </button>
              </div>
            ) : (
              <div className="space-y-3">
                {projects.map((project) => (
                  <div
                    key={project.project_id}
                    onClick={() => onSelectProject(project)}
                    className="cgi-card p-4 rounded-xl bg-slate-900/60 flex flex-col justify-between space-y-3 group hover:border-[#E31937]/60 cursor-pointer"
                  >
                    <div>
                      <div className="flex items-center justify-between mb-1.5">
                        <span className="badge badge-cgi text-[10px]">
                          Phase: {project.phase}
                        </span>
                        <div className="flex items-center gap-2">
                          <span className="text-[10px] text-slate-500 font-mono">
                            ID: {project.project_id.substring(0, 8)}
                          </span>
                          <button
                            onClick={(e) => {
                              e.stopPropagation();
                              onOpenEditProjectModal(project);
                            }}
                            className="text-slate-500 hover:text-[#FF4D6D] text-xs p-0.5 opacity-0 group-hover:opacity-100 transition-opacity"
                            title="Edit project"
                          >
                            ✏️
                          </button>
                          <button
                            onClick={(e) => {
                              e.stopPropagation();
                              onDeleteProject(project);
                            }}
                            className="text-slate-500 hover:text-red-400 text-xs p-0.5 opacity-0 group-hover:opacity-100 transition-opacity"
                            title="Delete project"
                          >
                            🗑️
                          </button>
                        </div>
                      </div>

                      <h4 className="text-base font-bold text-white group-hover:text-[#FF4D6D] transition-colors">
                        {project.name}
                      </h4>

                      {project.title && (
                        <p className="text-xs text-slate-300 font-medium mt-0.5 line-clamp-1">
                          {project.title}
                        </p>
                      )}

                      {project.problem_statement && (
                        <div className="relative group/problem mt-2">
                          <div className="text-xs text-slate-400 italic bg-slate-950/60 p-2.5 rounded-lg border border-slate-800/80 max-h-24 overflow-y-auto leading-relaxed pr-8">
                            "{project.problem_statement}"
                          </div>
                          <button
                            onClick={(e) => {
                              e.stopPropagation();
                              setModalData({
                                title: `Problem Statement — ${project.name}`,
                                subtitle: `Client: ${selectedClient?.name}`,
                                content: project.problem_statement || '',
                              });
                            }}
                            className="absolute top-2 right-2 text-slate-400 hover:text-[#FF4D6D] text-xs p-1 bg-slate-900/80 rounded hover:bg-slate-800 transition-colors"
                            title="Magnify Problem Statement"
                          >
                            🔍
                          </button>
                        </div>
                      )}
                    </div>

                    <div className="flex items-center justify-between pt-2 border-t border-slate-800/60 text-xs text-slate-400">
                      <span>Status: <strong className="text-slate-200 capitalize">{project.status}</strong></span>
                      <span className="text-[#FF4D6D] font-medium group-hover:translate-x-1 transition-transform">
                        Open Workspace →
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

      </div>

      {/* Magnify / View Text Modal */}
      {modalData && (
        <ViewTextModal
          isOpen={Boolean(modalData)}
          onClose={() => setModalData(null)}
          title={modalData.title}
          subtitle={modalData.subtitle}
          initialContent={modalData.content}
          isEditable={false}
        />
      )}
    </div>
  );
};
