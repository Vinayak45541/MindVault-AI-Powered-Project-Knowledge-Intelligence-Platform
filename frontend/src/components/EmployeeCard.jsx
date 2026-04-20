import { useEffect, useState } from "react";

function EmployeeCard({ module, projectId }) {
  const [open, setOpen] = useState(false);
  const [decisions, setDecisions] = useState([]);
  const [loadingDecisions, setLoadingDecisions] = useState(false);

  const API_BASE = "http://127.0.0.1:8000";

  if (!module) return null;

  const isCompleted = module.progress === 100;

  const progressLabel = isCompleted
    ? "Completed"
    : `${module.progress}%`;

  const progressColor = isCompleted ? "#4CAF50" : "#2196F3";

  useEffect(() => {
    if (!open) return;

    let ignore = false;

    async function fetchDecisions() {
      try {
        setLoadingDecisions(true);

        const res = await fetch(
          `${API_BASE}/decisions/${projectId}/${module.module_id}`
        );

        const data = await res.json();

        if (!ignore) {
          setDecisions(Array.isArray(data) ? data : []);
        }
      } catch (err) {
        console.error("Decision fetch failed:", err);
        if (!ignore) setDecisions([]);
      } finally {
        if (!ignore) setLoadingDecisions(false);
      }
    }

    fetchDecisions();

    return () => {
      ignore = true;
    };
  }, [open, projectId, module.module_id]);

  return (
    <div className="employee-card">
      <div
        className="module-header"
        onClick={() => setOpen((prev) => !prev)}
        role="button"
        tabIndex={0}
        onKeyDown={(e) => {
          if (e.key === "Enter" || e.key === " ") {
            e.preventDefault();
            setOpen((prev) => !prev);
          }
        }}
      >
        <h3>
          {module.name} — {progressLabel}
        </h3>

        <div className="progress-bar" aria-label={`${module.name} progress`}>
          <div
            className="progress-fill"
            style={{
              width: `${module.progress}%`,
              backgroundColor: progressColor,
            }}
          />
        </div>
      </div>

      <div className="module-details">
        <p>
          <strong>Status:</strong> {module.status}
        </p>

        <p>
          <strong>Technologies:</strong>{" "}
          {(module.technologies || []).length > 0
            ? module.technologies.join(", ")
            : "N/A"}
        </p>

        {open && (
          <div className="decision-block">
            <h4>Recent Decisions</h4>

            {loadingDecisions ? (
              <p>Loading decisions...</p>
            ) : decisions.length === 0 ? (
              <p>No decisions found.</p>
            ) : (
              decisions.map((d) => (
                <div key={d.decision_id} className="decision-item">
                  <p>✔ {d.decision_text}</p>

                  {d.reason && (
                    <p className="decision-reason">
                      <strong>Reason:</strong> {d.reason}
                    </p>
                  )}

                  {d.source_type && (
                    <p className="decision-source">
                      <strong>Source:</strong> {d.source_type}
                    </p>
                  )}
                </div>
              ))
            )}
          </div>
        )}
      </div>
    </div>
  );
}

export default EmployeeCard;