import React, { useState, useEffect } from 'react';
import { useToast } from './ToastContext';
import { MarkdownRenderer } from './MarkdownRenderer';

interface ViewTextModalProps {
  isOpen: boolean;
  onClose: () => void;
  title: string;
  subtitle?: string;
  initialContent: string;
  isEditable?: boolean;
  onSave?: (newContent: string) => Promise<void> | void;
  icon?: string;
}

export const ViewTextModal: React.FC<ViewTextModalProps> = ({
  isOpen,
  onClose,
  title,
  subtitle,
  initialContent,
  isEditable = false,
  onSave,
  icon = '🔍',
}) => {
  const [text, setText] = useState(initialContent);
  const [saving, setSaving] = useState(false);
  const { showSuccess, showError } = useToast();

  useEffect(() => {
    let contentToDisplay = initialContent || '';
    if (contentToDisplay && typeof contentToDisplay === 'string' && (contentToDisplay.trim().startsWith('{') || contentToDisplay.trim().startsWith('['))) {
      try {
        const parsed = JSON.parse(contentToDisplay.trim());
        if (parsed && typeof parsed === 'object' && !Array.isArray(parsed)) {
          const parts: string[] = [];

          if (parsed.user_role || parsed.feature_goal || parsed.business_value) {
            if (parsed.user_role) parts.push(`**As a** ${parsed.user_role}`);
            if (parsed.feature_goal) parts.push(`**I want to** ${parsed.feature_goal}`);
            if (parsed.business_value) parts.push(`**So that** ${parsed.business_value}`);
          }

          if (parsed.description && typeof parsed.description === 'string') {
            parts.push(`**Description**:\n${parsed.description}`);
          }

          const ac = parsed.acceptance_criteria || parsed.criteria || parsed.gherkin;
          if (ac) {
            let formattedAc = '';
            if (Array.isArray(ac)) {
              formattedAc = ac.map((item: any) => (typeof item === 'string' && !item.trim().startsWith('*') ? `* ${item}` : String(item))).join('\n\n');
            } else {
              formattedAc = String(ac);
            }
            parts.push(`### Acceptance Criteria\n${formattedAc}`);
          }

          if (parts.length > 0) {
            contentToDisplay = parts.join('\n\n');
          }
        }
      } catch (e) {
        // Fall back to raw string
      }
    }
    setText(contentToDisplay);
  }, [initialContent, isOpen]);

  if (!isOpen) return null;

  const handleCopy = () => {
    navigator.clipboard.writeText(text);
    showSuccess('Copied to Clipboard', 'Text content copied to system clipboard.');
  };

  const handleSave = async () => {
    if (!onSave) return;
    setSaving(true);
    try {
      await onSave(text);
      onClose();
    } catch (err: any) {
      showError('Save Failed', err);
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/10 backdrop-blur-md animate-fadeIn">
      <div className="cgi-card w-full max-w-2xl bg-gradient-to-b from-[#0F172A] to-[#090D16] border border-slate-700 rounded-2xl shadow-2xl p-6 space-y-4">
        {/* Header */}
        <div className="flex items-start justify-between pb-3 border-b border-slate-800">
          <div className="flex items-center gap-2.5">
            <span className="text-xl">{isEditable ? '✏️' : icon}</span>
            <div>
              <h3 className="text-lg font-bold text-white tracking-tight">{title}</h3>
              {subtitle && <p className="text-xs text-slate-400 mt-0.5">{subtitle}</p>}
            </div>
          </div>
          <button
            onClick={onClose}
            className="text-slate-400 hover:text-white text-lg px-2 py-1"
          >
            ✕
          </button>
        </div>

        {/* Content Box */}
        {isEditable ? (
          <div className="space-y-1">
            <label className="text-xs text-slate-400 block font-medium">Edit text content:</label>
            <textarea
              rows={10}
              value={text}
              onChange={(e) => setText(e.target.value)}
              className="w-full bg-slate-950 border border-slate-700 rounded-xl p-3.5 text-sm text-white focus:outline-none focus:border-[#E31937] leading-relaxed font-sans"
              placeholder="Enter details..."
            />
          </div>
        ) : (
          <div className="bg-slate-950 p-4 rounded-xl border border-slate-800 max-h-[50vh] overflow-y-auto font-sans leading-relaxed text-sm text-slate-200">
            {text ? <MarkdownRenderer content={text} /> : <span className="text-slate-500 italic">No text provided.</span>}
          </div>
        )}

        {/* Footer Actions */}
        <div className="flex items-center justify-end gap-3 pt-2 border-t border-slate-800/80">
          {!isEditable ? (
            <>
              <button
                onClick={handleCopy}
                className="btn-cgi-secondary text-xs py-2 px-4"
              >
                📋 Copy Text
              </button>
              <button
                onClick={onClose}
                className="btn-cgi-primary text-xs py-2 px-4"
              >
                Close
              </button>
            </>
          ) : (
            <>
              <button
                onClick={onClose}
                className="btn-cgi-secondary text-xs py-2 px-4"
                disabled={saving}
              >
                Cancel
              </button>
              <button
                onClick={handleSave}
                disabled={saving}
                className="btn-cgi-primary text-xs py-2 px-4"
              >
                {saving ? 'Saving...' : '💾 Save Changes'}
              </button>
            </>
          )}
        </div>
      </div>
    </div>
  );
};
