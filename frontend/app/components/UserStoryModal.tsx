import React from 'react';
import { MarkdownRenderer } from './MarkdownRenderer';
import { useToast } from './ToastContext';
import { UserStoryItem } from '../services/api';
import { formatSingleStoryToMarkdown } from './WorkspaceScreen';

interface UserStoryModalProps {
  isOpen: boolean;
  onClose: () => void;
  story: UserStoryItem | null;
  projectName?: string;
  onStatusToggle?: (id: string, currentStatus: string) => void;
}

export const UserStoryModal: React.FC<UserStoryModalProps> = ({
  isOpen,
  onClose,
  story,
  projectName,
  onStatusToggle,
}) => {
  const { showSuccess } = useToast();

  if (!isOpen || !story) return null;

  // Extract role, goal, value, criteria safely even if raw_content was JSON
  let role = story.user_role;
  let goal = story.feature_goal;
  let value = story.business_value;
  // Always prefer the structured DB field; only fall back to raw_content parsing if null
  let criteria = story.acceptance_criteria;

  // If acceptance_criteria DB field is missing, try to extract it from raw_content
  if (!criteria && story.raw_content) {
    const trimmed = story.raw_content.trim();
    if (trimmed.startsWith('{') || trimmed.startsWith('[')) {
      try {
        const p = JSON.parse(trimmed);
        if (p && typeof p === 'object' && !Array.isArray(p)) {
          if (!role) role = p.user_role || p.role || p.persona;
          if (!goal) goal = p.feature_goal || p.goal || p.description || p.want;
          if (!value) value = p.business_value || p.value || p.so_that;
          const ac = p.acceptance_criteria || p.criteria || p.gherkin;
          if (Array.isArray(ac)) {
            criteria = ac.map((item: any) =>
              typeof item === 'string' && !item.trim().startsWith('*') ? `* ${item}` : String(item)
            ).join('\n\n');
          } else if (ac) {
            criteria = String(ac);
          }
        }
      } catch {
        // ignore parse errors — leave criteria null
      }
    } else {
      // raw_content is plain text/markdown — use it directly
      criteria = trimmed;
    }
  }

  const handleCopyMarkdown = () => {
    const markdown = formatSingleStoryToMarkdown(story);
    navigator.clipboard.writeText(markdown);
    showSuccess('Copied', `User Story ${story.story_number} copied as Markdown.`);
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/10 backdrop-blur-md animate-fadeIn">
      <div className="cgi-card w-full max-w-3xl bg-gradient-to-b from-[#0F172A] to-[#090D16] border border-slate-700 rounded-2xl shadow-2xl p-6 space-y-4 max-h-[85vh] flex flex-col">
        {/* Header */}
        <div className="flex items-center justify-between pb-3 border-b border-slate-800">
          <div className="flex items-center gap-3">
            <span className="px-2.5 py-1 rounded bg-[#E31937]/20 border border-[#E31937]/60 text-[#FF4D6D] font-mono font-bold text-xs">
              {story.story_number}
            </span>
            <div>
              <h3 className="text-base font-bold text-white tracking-tight">{story.title}</h3>
              {projectName && <p className="text-xs text-slate-400 mt-0.5">Project: {projectName}</p>}
            </div>
          </div>

          <div className="flex items-center gap-2">
            {onStatusToggle && (
              <button
                onClick={() => onStatusToggle(story.id, story.status)}
                className={`px-2.5 py-1 rounded text-xs font-mono transition-colors border ${
                  story.status === 'approved'
                    ? 'bg-emerald-950 text-emerald-400 border-emerald-800 hover:bg-emerald-900'
                    : 'bg-amber-950 text-amber-400 border-amber-800 hover:bg-amber-900'
                }`}
              >
                {story.status === 'approved' ? 'Approved ✓' : 'Draft ⚠️'}
              </button>
            )}

            <button
              onClick={onClose}
              className="text-slate-400 hover:text-white text-lg px-2 py-1"
            >
              ✕
            </button>
          </div>
        </div>

        {/* Content Body */}
        <div className="flex-1 overflow-y-auto space-y-4 pr-1">
          {/* User Persona / Goal / Value Cards */}
          {(role || goal || value) && (
            <div className="bg-slate-950/80 p-3.5 rounded-xl border border-slate-800 text-xs space-y-2">
              {role && (
                <div className="flex items-start gap-2">
                  <span className="text-slate-500 font-bold w-16 shrink-0">As a:</span>
                  <span className="text-slate-200 font-medium">{role}</span>
                </div>
              )}
              {goal && (
                <div className="flex items-start gap-2">
                  <span className="text-slate-500 font-bold w-16 shrink-0">I want to:</span>
                  <span className="text-slate-200 font-medium">{goal}</span>
                </div>
              )}
              {value && (
                <div className="flex items-start gap-2">
                  <span className="text-slate-500 font-bold w-16 shrink-0">So that:</span>
                  <span className="text-slate-200 font-medium">{value}</span>
                </div>
              )}
            </div>
          )}

          {/* Acceptance Criteria Box */}
          <div className="bg-slate-950 p-4 rounded-xl border border-slate-800 leading-relaxed text-xs">
            <span className="text-xs font-bold text-amber-400 uppercase tracking-wider block mb-2">
              📋 Acceptance Criteria (Gherkin Scenarios)
            </span>
            <MarkdownRenderer content={criteria || 'No acceptance criteria defined.'} />
          </div>
        </div>

        {/* Footer Actions */}
        <div className="flex items-center justify-between pt-3 border-t border-slate-800">
          <button
            onClick={handleCopyMarkdown}
            className="btn-cgi-secondary text-xs py-2 px-4"
          >
            📋 Copy Markdown
          </button>

          <button
            onClick={onClose}
            className="btn-cgi-primary text-xs py-2 px-5"
          >
            Close
          </button>
        </div>
      </div>
    </div>
  );
};
