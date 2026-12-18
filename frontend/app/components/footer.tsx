import { Project } from "../services/api";

export interface FooterStats {
  questionsAnswered: number;
  totalQuestions: number;
  storiesCount: number;
  checklistCompleted?: number;
  checklistTotal?: number;
}

interface FooterProps {
  project: Project | null;
  stats?: FooterStats | null;
}

export const Footer = ({ project, stats }: FooterProps) => {
  const questionsVal = project && stats ? `${stats.questionsAnswered} / ${stats.totalQuestions}` : (project ? '0 / 0' : '');
  const storiesVal = project && stats ? `${stats.storiesCount}` : (project ? '0' : '');
  const checklistVal = project && stats && stats.checklistTotal !== undefined
    ? `${stats.checklistCompleted || 0} / ${stats.checklistTotal}`
    : (project ? '0 / 0' : '');

  return (
    <footer className="flex items-center justify-between px-6 flex-shrink-0 bg-[#0F172A] h-7 footer-border">
      <div className="flex items-center gap-5">
        {project && (
          <>
            {/* Questions Answered */}
            <div className="flex items-center gap-1.5">
              <span className="text-[rgba(255,255,255,0.35)] text-xs">
                Questions answered:
              </span>
              <span
                style={{
                  color: "rgba(255,255,255,0.75)",
                  fontFamily: "'JetBrains Mono', monospace",
                  fontSize: "12px",
                  fontWeight: 500,
                }}
              >
                {questionsVal}
              </span>
            </div>

            {/* BSA Checklist */}
            <div className="flex items-center gap-1.5">
              <span className="text-[rgba(255,255,255,0.35)] text-xs">
                BSA checklist:
              </span>
              <span
                style={{
                  color: stats?.checklistTotal && stats.checklistCompleted === stats.checklistTotal && stats.checklistTotal > 0
                    ? "#34D399"
                    : "rgba(255,255,255,0.75)",
                  fontFamily: "'JetBrains Mono', monospace",
                  fontSize: "12px",
                  fontWeight: 500,
                }}
              >
                {checklistVal}
              </span>
            </div>

            {/* Stories Generated */}
            <div className="flex items-center gap-1.5">
              <span className="text-[rgba(255,255,255,0.35)] text-xs">
                Stories generated:
              </span>
              <span
                style={{
                  color: "rgba(255,255,255,0.75)",
                  fontFamily: "'JetBrains Mono', monospace",
                  fontSize: "12px",
                  fontWeight: 500,
                }}
              >
                {storiesVal}
              </span>
            </div>
          </>
        )}
      </div>

      <div className="flex items-center gap-1.5">
        <span className="w-1 h-1 rounded-full bg-[#DA291C]" />
        <span
          style={{
            color: "rgba(255,255,255,0.3)",
            fontFamily: "'JetBrains Mono', monospace",
            fontSize: "12px",
          }}
        >
          causeway v0.1.0-mvp · context bound
        </span>
      </div>
    </footer>
  );
};
