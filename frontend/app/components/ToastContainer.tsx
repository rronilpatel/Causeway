import React from 'react';
import { useToast, ToastItem } from './ToastContext';
import { ViewTextModal } from './ViewTextModal';

export const ToastContainer: React.FC = () => {
  const { toasts, dismissToast } = useToast();
  const [modalDetails, setModalDetails] = React.useState<{ title: string; content: string } | null>(null);

  if (toasts.length === 0 && !modalDetails) return null;

  return (
    <>
      <div className="fixed top-4 right-4 z-50 flex flex-col gap-3 max-w-md w-full pointer-events-none px-2">
        {toasts.map((toast) => (
          <ToastCard
            key={toast.id}
            toast={toast}
            onDismiss={() => dismissToast(toast.id)}
            onViewDetails={(title, content) => setModalDetails({ title, content })}
          />
        ))}
      </div>

      {modalDetails && (
        <ViewTextModal
          isOpen={Boolean(modalDetails)}
          onClose={() => setModalDetails(null)}
          title={`Error Details — ${modalDetails.title}`}
          subtitle="Causeway System Diagnosis"
          initialContent={modalDetails.content}
          isEditable={false}
        />
      )}
    </>
  );
};

const ToastCard: React.FC<{
  toast: ToastItem;
  onDismiss: () => void;
  onViewDetails: (title: string, content: string) => void;
}> = ({ toast, onDismiss, onViewDetails }) => {
  const getTheme = () => {
    switch (toast.type) {
      case 'error':
        return {
          border: 'border-l-4 border-l-[#E31937] border-red-950/80',
          bg: 'bg-gradient-to-r from-[#1A0A10] via-[#0F172A] to-[#0F172A]',
          icon: '🚨',
          iconBg: 'bg-[#3B0A14] text-[#FF4D6D] border border-red-900/60',
          titleColor: 'text-[#FF4D6D]',
          shadow: 'shadow-[0_4px_20px_rgba(227,25,55,0.25)]',
        };
      case 'warning':
        return {
          border: 'border-l-4 border-l-amber-500 border-amber-950/80',
          bg: 'bg-gradient-to-r from-[#1C1305] via-[#0F172A] to-[#0F172A]',
          icon: '⚠️',
          iconBg: 'bg-amber-950 text-amber-300 border border-amber-800/60',
          titleColor: 'text-amber-300',
          shadow: 'shadow-[0_4px_20px_rgba(217,119,6,0.2)]',
        };
      case 'success':
        return {
          border: 'border-l-4 border-l-emerald-500 border-emerald-950/80',
          bg: 'bg-gradient-to-r from-[#031C14] via-[#0F172A] to-[#0F172A]',
          icon: '✓',
          iconBg: 'bg-emerald-950 text-emerald-300 border border-emerald-800/60',
          titleColor: 'text-emerald-300',
          shadow: 'shadow-[0_4px_20px_rgba(16,185,129,0.2)]',
        };
      case 'info':
      default:
        return {
          border: 'border-l-4 border-l-blue-500 border-blue-950/80',
          bg: 'bg-gradient-to-r from-[#08152D] via-[#0F172A] to-[#0F172A]',
          icon: 'ℹ️',
          iconBg: 'bg-blue-950 text-blue-300 border border-blue-800/60',
          titleColor: 'text-blue-300',
          shadow: 'shadow-[0_4px_20px_rgba(59,130,246,0.2)]',
        };
    }
  };

  const theme = getTheme();

  return (
    <div
      className={`pointer-events-auto p-3.5 rounded-xl ${theme.bg} ${theme.border} ${theme.shadow} backdrop-blur-md transition-all duration-300 transform translate-x-0 opacity-100 flex items-start gap-3 relative group`}
    >
      <span className={`w-7 h-7 rounded-lg flex items-center justify-center shrink-0 text-xs font-bold ${theme.iconBg}`}>
        {theme.icon}
      </span>

      <div className="flex-1 min-w-0 pr-4">
        <h4 className={`text-xs font-bold ${theme.titleColor} flex items-center gap-2`}>
          <span>{toast.title}</span>
        </h4>

        <p className="text-xs text-slate-200 mt-0.5 leading-relaxed break-words whitespace-pre-wrap">
          {toast.message}
        </p>

        {toast.details && (
          <button
            onClick={() => onViewDetails(toast.title, toast.details!)}
            className="mt-2 text-[11px] font-mono text-slate-300 hover:text-white bg-slate-800/80 hover:bg-slate-700 px-2 py-1 rounded border border-slate-700 flex items-center gap-1.5 transition-colors"
          >
            <span>🔎</span>
            <span>View Full Details & Trace</span>
          </button>
        )}
      </div>

      <button
        onClick={onDismiss}
        className="text-slate-400 hover:text-white text-xs p-1 rounded-md hover:bg-slate-800/60 shrink-0 transition-colors"
        title="Dismiss Notification"
      >
        ✕
      </button>
    </div>
  );
};
