import React from 'react';

interface MarkdownRendererProps {
  content: string;
  className?: string;
}

export const MarkdownRenderer: React.FC<MarkdownRendererProps> = ({ content, className = '' }) => {
  if (!content) return null;

  const lines = content.split('\n');

  const renderInline = (text: string) => {
    // Replace **bold** and `code`
    const parts = text.split(/(\*\*.*?\*\*|`.*?`)/g);

    return parts.map((part, idx) => {
      if (part.startsWith('**') && part.endsWith('**')) {
        return (
          <strong key={idx} className="font-semibold text-white">
            {part.slice(2, -2)}
          </strong>
        );
      }
      if (part.startsWith('`') && part.endsWith('`')) {
        return (
          <code
            key={idx}
            className="bg-slate-900 text-emerald-400 font-mono text-[11px] px-1.5 py-0.5 rounded border border-slate-800"
          >
            {part.slice(1, -1)}
          </code>
        );
      }
      return part;
    });
  };

  return (
    <div className={`space-y-1.5 font-sans leading-relaxed text-slate-300 ${className}`}>
      {lines.map((line, lineIdx) => {
        const trimmed = line.trim();
        if (!trimmed) {
          return <div key={lineIdx} className="h-1" />;
        }

        if (trimmed.startsWith('### ')) {
          return (
            <h3 key={lineIdx} className="text-sm font-bold text-amber-400 mt-2 mb-1 flex items-center gap-1.5">
              {renderInline(trimmed.replace(/^###\s+/, ''))}
            </h3>
          );
        }

        if (trimmed.startsWith('#### ')) {
          return (
            <h4 key={lineIdx} className="text-xs font-bold text-slate-200 mt-2 mb-1">
              {renderInline(trimmed.replace(/^####\s+/, ''))}
            </h4>
          );
        }

        if (trimmed.startsWith('- ') || trimmed.startsWith('• ')) {
          const itemText = trimmed.replace(/^[-•]\s+/, '');
          return (
            <div key={lineIdx} className="flex items-start gap-2 text-xs text-slate-300 ml-2">
              <span className="text-slate-500 mt-0.5">•</span>
              <span>{renderInline(itemText)}</span>
            </div>
          );
        }

        const matchNum = trimmed.match(/^(\d+)\.\s+(.*)/);
        if (matchNum) {
          return (
            <div key={lineIdx} className="flex items-start gap-2 text-xs text-slate-300 ml-2">
              <span className="text-amber-400 font-mono text-[11px] font-bold">{matchNum[1]}.</span>
              <span>{renderInline(matchNum[2])}</span>
            </div>
          );
        }

        return (
          <p key={lineIdx} className="text-xs text-slate-300">
            {renderInline(trimmed)}
          </p>
        );
      })}
    </div>
  );
};
