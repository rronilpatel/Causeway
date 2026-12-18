import React, { useEffect, useState } from 'react';
import { Client } from '../services/api';

interface NewProjectModalProps {
  isOpen: boolean;
  onClose: () => void;
  clients: Client[];
  selectedClientId?: string;
  mode?: 'create' | 'edit';
  initialName?: string;
  initialTitle?: string;
  initialProblemStatement?: string;
  initialProjectBrief?: string;
  onSubmit: (clientId: string, data: { name: string; title?: string; problem_statement?: string; project_brief?: string }) => Promise<void>;
}

export const NewProjectModal: React.FC<NewProjectModalProps> = ({
  isOpen,
  onClose,
  clients,
  selectedClientId,
  mode = 'create',
  initialName,
  initialTitle,
  initialProblemStatement,
  initialProjectBrief,
  onSubmit,
}) => {
  const [clientId, setClientId] = useState(selectedClientId || (clients[0]?.client_id || ''));
  const [name, setName] = useState('');
  const [title, setTitle] = useState('');
  const [problemStatement, setProblemStatement] = useState('');
  const [projectBrief, setProjectBrief] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const isEditMode = mode === 'edit';
  
  useEffect(() => {
    if (!isOpen) return;

    if (selectedClientId) {
      setClientId(selectedClientId);
    } else if (clients[0]?.client_id) {
      setClientId(clients[0].client_id);
    }

    setName(initialName ?? '');
    setTitle(initialTitle ?? '');
    setProblemStatement(initialProblemStatement ?? '');
    setProjectBrief(initialProjectBrief ?? '');
    setError(null);
  }, [
    isOpen,
    selectedClientId,
    clients,
    initialName,
    initialTitle,
    initialProblemStatement,
    initialProjectBrief,
  ]);

  if (!isOpen) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!name.trim()) {
      setError('Project identifier/name is required');
      return;
    }
    if (!clientId) {
      setError('Please select a client');
      return;
    }
    setError(null);
    setLoading(true);
    try {
      await onSubmit(clientId, {
        name: name.trim(),
        title: title.trim() || undefined,
        problem_statement: problemStatement.trim() || undefined,
        project_brief: projectBrief.trim() || undefined,
      });
      setName('');
      setTitle('');
      setProblemStatement('');
      setProjectBrief('');
      onClose();
    } catch (err: any) {
      setError(err.message || `Failed to ${isEditMode ? 'update' : 'create'} project`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/10 backdrop-blur-sm p-4">
      <div className="bg-slate-900 border border-slate-700 rounded-xl max-w-xl w-full p-6 shadow-2xl relative max-h-[90vh] overflow-y-auto">
        <button
          onClick={onClose}
          className="absolute top-4 right-4 text-slate-400 hover:text-white text-lg"
        >
          ✕
        </button>

        <h2 className="text-lg font-bold text-white mb-1 flex items-center gap-2">
          <span className="w-2 h-2 rounded-full bg-[#E31937]"></span>
          {isEditMode ? 'Edit Project Workspace' : 'Create New Project Workspace'}
        </h2>
        <p className="text-xs text-slate-400 mb-4">
          {isEditMode
            ? 'Update project scope, problem statement, and solution brief context.'
            : 'Define the project scope, problem statement, and solution brief for AI context assembly.'}
        </p>

        {error && (
          <div className="bg-red-500/10 border border-red-500/30 text-red-400 text-xs p-2.5 rounded mb-4">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="text-xs font-semibold text-slate-300 block mb-1">
              Client Organization *
            </label>
            <select
              value={clientId}
              onChange={(e) => setClientId(e.target.value)}
              className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:border-[#E31937]"
            >
              {clients.map((c) => (
                <option key={c.client_id} value={c.client_id}>
                  {c.name}
                </option>
              ))}
            </select>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <div>
              <label className="text-xs font-semibold text-slate-300 block mb-1">
                Project Code / Short Name *
              </label>
              <input
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="e.g. Causeway"
                className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:border-[#E31937]"
                autoFocus
              />
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-300 block mb-1">
                Full Project Title
              </label>
              <input
                type="text"
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                placeholder="e.g. AI-Driven Requirements Intelligence Workspace"
                className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:border-[#E31937]"
              />
            </div>
          </div>

          <div>
            <label className="text-xs font-semibold text-slate-300 block mb-1">
              Problem Statement (Context for AI)
            </label>
            <textarea
              rows={3}
              value={problemStatement}
              onChange={(e) => setProblemStatement(e.target.value)}
              placeholder="Describe the key problem, friction, and gaps this project aims to address..."
              className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-xs text-slate-200 focus:outline-none focus:border-[#E31937]"
            />
          </div>

          <div>
            <label className="text-xs font-semibold text-slate-300 block mb-1">
              Project Solution Brief
            </label>
            <textarea
              rows={3}
              value={projectBrief}
              onChange={(e) => setProjectBrief(e.target.value)}
              placeholder="Outline the vision, solution approach, and key goals..."
              className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-xs text-slate-200 focus:outline-none focus:border-[#E31937]"
            />
          </div>

          <div className="flex justify-end gap-3 pt-2">
            <button
              type="button"
              onClick={onClose}
              className="btn-cgi-secondary text-xs"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="btn-cgi-primary text-xs"
            >
              {loading
                ? `${isEditMode ? 'Saving' : 'Creating'}...`
                : `${isEditMode ? 'Save Changes' : 'Create Project'}`}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};
