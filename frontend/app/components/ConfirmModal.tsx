import React from 'react';

export interface ConfirmModalState {
  isOpen: boolean;
  title: string;
  message: string;
  confirmText?: string;
  cancelText?: string;
  variant?: 'danger' | 'warning' | 'info';
  onConfirm: () => void | Promise<void>;
}

interface ConfirmModalProps {
  state: ConfirmModalState | null;
  onClose: () => void;
}

export const ConfirmModal: React.FC<ConfirmModalProps> = ({ state, onClose }) => {
  if (!state || !state.isOpen) return null;

  const {
    title,
    message,
    confirmText = 'Confirm',
    cancelText = 'Cancel',
    variant = 'danger',
    onConfirm,
  } = state;

  const handleConfirm = async () => {
    await onConfirm();
    onClose();
  };

  const isDanger = variant === 'danger';

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/10 backdrop-blur-md animate-fadeIn">
      <div className="cgi-card w-full max-w-md bg-gradient-to-b from-[#0F172A] to-[#090D16] border border-slate-700 rounded-2xl shadow-2xl p-6 space-y-4">
        {/* Header */}
        <div className="flex items-center gap-3 pb-3 border-b border-slate-800">
          <div
            className={`p-2.5 rounded-xl border flex items-center justify-center text-xl shrink-0 ${
              isDanger
                ? 'bg-red-950/60 border-red-800/80 text-red-400'
                : 'bg-amber-950/60 border-amber-800/80 text-amber-400'
            }`}
          >
            {isDanger ? '🗑️' : '⚠️'}
          </div>
          <div>
            <h3 className="text-base font-bold text-white tracking-tight">{title}</h3>
            <p className="text-xs text-slate-400 mt-0.5">Action Confirmation Required</p>
          </div>
        </div>

        {/* Message */}
        <div className="text-xs text-slate-300 leading-relaxed bg-slate-950/80 p-3.5 rounded-xl border border-slate-800/80">
          {message}
        </div>

        {/* Actions */}
        <div className="flex items-center justify-end gap-2.5 pt-2">
          <button onClick={onClose} className="btn-cgi-secondary text-xs py-2 px-4">
            {cancelText}
          </button>
          <button
            onClick={handleConfirm}
            className={`text-xs py-2 px-4 font-bold rounded-lg transition-all shadow-md ${
              isDanger
                ? 'bg-red-600 hover:bg-red-500 text-white border border-red-500 shadow-red-900/30'
                : 'btn-cgi-primary'
            }`}
          >
            {confirmText}
          </button>
        </div>
      </div>
    </div>
  );
};
