import React, { useState } from 'react';

interface NewClientModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSubmit: (name: string, outputStyle: string) => Promise<void>;
  mode?: 'create' | 'edit';
  initialName?: string;
  initialOutputStyle?: string;
}

export const NewClientModal: React.FC<NewClientModalProps> = ({
  isOpen,
  onClose,
  onSubmit,
  mode = 'create',
  initialName,
  initialOutputStyle,
}) => {
  const [name, setName] = useState('');
  const [outputStyle, setOutputStyle] = useState('markdown');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const isEditMode = mode === 'edit';

  React.useEffect(() => {
    if (!isOpen) return;
    setName(initialName ?? '');
    setOutputStyle(initialOutputStyle ?? 'markdown');
    setError(null);
  }, [isOpen, initialName, initialOutputStyle]);

  if (!isOpen) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!name.trim()) {
      setError('Client name is required');
      return;
    }
    setError(null);
    setLoading(true);
    try {
      await onSubmit(name.trim(), outputStyle);
      setName('');
      setOutputStyle('markdown');
      onClose();
    } catch (err: any) {
      setError(err.message || `Failed to ${isEditMode ? 'update' : 'create'} client`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/10 backdrop-blur-sm p-4">
      <div className="bg-slate-900 border border-slate-700 rounded-xl max-w-md w-full p-6 shadow-2xl relative">
        <button
          onClick={onClose}
          className="absolute top-4 right-4 text-slate-400 hover:text-white text-lg"
        >
          ✕
        </button>

        <h2 className="text-lg font-bold text-white mb-1 flex items-center gap-2">
          <span className="w-2 h-2 rounded-full bg-[#E31937]"></span>
          {isEditMode ? 'Edit Client' : 'Create New Client'}
        </h2>
        <p className="text-xs text-slate-400 mb-4">
          {isEditMode
            ? 'Update client profile settings and output template.'
            : 'Add an enterprise client organization to group project requirements.'}
        </p>

        {error && (
          <div className="bg-red-500/10 border border-red-500/30 text-red-400 text-xs p-2.5 rounded mb-4">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="text-xs font-semibold text-slate-300 block mb-1">
              Client / Organization Name *
            </label>
            <input
              type="text"
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder="e.g. Team Kittens Can't Type"
              className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:border-[#E31937]"
              autoFocus
            />
          </div>

          <div>
            <label className="text-xs font-semibold text-slate-300 block mb-1">
              Output Style Template
            </label>
            <select
              value={outputStyle}
              onChange={(e) => setOutputStyle(e.target.value)}
              className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:border-[#E31937]"
            >
              <option value="markdown">Markdown (Standard)</option>
              <option value="jira">Jira Markup</option>
              <option value="azure_devops">Azure DevOps Format</option>
            </select>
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
                : `${isEditMode ? 'Save Changes' : 'Create Client'}`}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};
