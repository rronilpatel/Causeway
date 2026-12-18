import React, { createContext, useContext, useState, useCallback, ReactNode } from 'react';

export interface ToastItem {
  id: string;
  type: 'error' | 'warning' | 'success' | 'info';
  title: string;
  message: string;
  details?: string;
  duration?: number;
}

interface ToastContextValue {
  toasts: ToastItem[];
  showToast: (item: Omit<ToastItem, 'id'>) => string;
  showError: (title: string, error: any) => string;
  showSuccess: (title: string, message: string) => string;
  showWarning: (title: string, message: string) => string;
  showInfo: (title: string, message: string) => string;
  dismissToast: (id: string) => void;
}

const ToastContext = createContext<ToastContextValue | undefined>(undefined);

export const ToastProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [toasts, setToasts] = useState<ToastItem[]>([]);

  const dismissToast = useCallback((id: string) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  }, []);

  const showToast = useCallback(
    (item: Omit<ToastItem, 'id'>) => {
      const id = `toast-${Date.now()}-${Math.random().toString(36).substr(2, 4)}`;
      const newToast: ToastItem = { ...item, id };
      setToasts((prev) => [...prev, newToast]);

      const duration = item.duration ?? 7000;
      if (duration > 0) {
        setTimeout(() => {
          dismissToast(id);
        }, duration);
      }
      return id;
    },
    [dismissToast]
  );

  const showError = useCallback(
    (title: string, error: any) => {
      let message = 'An unexpected error occurred.';
      let details: string | undefined = undefined;

      if (typeof error === 'string') {
        message = error;
      } else if (error instanceof Error) {
        message = error.message;
        if (error.stack && error.stack !== error.message) {
          details = error.stack;
        }
      } else if (error && typeof error === 'object') {
        message = error.message || error.detail || JSON.stringify(error);
      }

      // If message is very long (e.g. multi-line gatekeeper findings), split first paragraph for preview and full text for details
      if (message.length > 200 || message.includes('\n')) {
        const lines = message.split('\n').filter((l) => l.trim());
        const firstLine = lines[0] || message.slice(0, 150);
        details = message;
        message = firstLine.length > 160 ? firstLine.slice(0, 150) + '...' : firstLine;
      }

      return showToast({
        type: 'error',
        title,
        message,
        details,
        duration: 9000,
      });
    },
    [showToast]
  );

  const showSuccess = useCallback(
    (title: string, message: string) => {
      return showToast({ type: 'success', title, message, duration: 4000 });
    },
    [showToast]
  );

  const showWarning = useCallback(
    (title: string, message: string) => {
      return showToast({ type: 'warning', title, message, duration: 6000 });
    },
    [showToast]
  );

  const showInfo = useCallback(
    (title: string, message: string) => {
      return showToast({ type: 'info', title, message, duration: 5000 });
    },
    [showToast]
  );

  return (
    <ToastContext.Provider
      value={{
        toasts,
        showToast,
        showError,
        showSuccess,
        showWarning,
        showInfo,
        dismissToast,
      }}
    >
      {children}
    </ToastContext.Provider>
  );
};

export const useToast = (): ToastContextValue => {
  const context = useContext(ToastContext);
  if (!context) {
    throw new Error('useToast must be used within a ToastProvider');
  }
  return context;
};
