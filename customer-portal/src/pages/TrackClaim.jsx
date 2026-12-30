import React, { useState } from "react";

export default function TrackClaim() {
  const [claimId, setClaimId] = useState("");
  const [claimDetails, setClaimDetails] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSearch = async (e) => {
    e.preventDefault();
    if (!claimId.trim()) return;

    setLoading(true);

    try {
      // Backend API connect panna vendiya edam
      const response = await fetch(`http://localhost:8000/api/claims/${claimId.trim()}`);
      if (response.ok) {
        const data = await response.json();
        setClaimDetails(data);
      } else {
        throw new Error("Fallback to demo data");
      }
    } catch {
      // Backend innum run aagala na indha demo status timeline kaattum
      setClaimDetails({
        claimId: claimId.trim().toUpperCase(),
        policyNumber: "POL-2026-884920",
        vehicleNumber: "TN 09 AB 1234",
        submittedDate: "28 Dec 2026",
        estimatedAmount: "₹34,500",
        currentStage: 3, // 1: Submitted, 2: OCR Verified, 3: AI Anomaly Check, 4: Reviewer Decision
        overallStatus: "Under Human Reviewer Assessment",
        aiSummary: "Documents verified via OCR. No duplicate or cost anomalies detected.",
        steps: [
          { step: 1, title: "Claim & Documents Submitted", status: "Completed", time: "28 Dec 2026, 09:30 AM" },
          { step: 2, title: "OCR & Policy Verification", status: "Completed", time: "28 Dec 2026, 09:32 AM" },
          { step: 3, title: "AI Anomaly & Consistency Check", status: "Completed", time: "28 Dec 2026, 09:33 AM" },
          { step: 4, title: "Final Human Reviewer Decision", status: "In Progress", time: "Pending Approval" },
        ],
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={styles.container}>
      <h2 style={styles.heading}>Track Motor Claim Status</h2>
      <p style={styles.subtext}>
        Enter your Claim Reference ID to view real-time AI verification and approval progress.
      </p>

      {/* Search Form */}
      <form onSubmit={handleSearch} style={styles.searchForm}>
        <input
          type="text"
          placeholder="Enter Claim ID (e.g., CLM-2026-101)"
          value={claimId}
          onChange={(e) => setClaimId(e.target.value)}
          required
          style={styles.input}
        />
        <button type="submit" disabled={loading} style={styles.button}>
          {loading ? "Checking..." : "Track Claim"}
        </button>
      </form>

      {/* Result Card */}
      {claimDetails && (
        <div style={styles.resultSection}>
          {/* Top Overview Box */}
          <div style={styles.summaryCard}>
            <div style={styles.summaryHeader}>
              <h3 style={styles.claimTitle}>Claim ID: {claimDetails.claimId}</h3>
              <span style={styles.statusBadge}>{claimDetails.overallStatus}</span>
            </div>

            <div style={styles.metaGrid}>
              <div><strong>Policy No:</strong> {claimDetails.policyNumber}</div>
              <div><strong>Vehicle:</strong> {claimDetails.vehicleNumber}</div>
              <div><strong>Submitted On:</strong> {claimDetails.submittedDate}</div>
              <div><strong>Claim Amount:</strong> {claimDetails.estimatedAmount}</div>
            </div>

            <div style={styles.aiNote}>
              <strong>AI Verification Note:</strong> {claimDetails.aiSummary}
            </div>
          </div>

          {/* Step-by-Step Progress Timeline */}
          <div style={styles.timelineCard}>
            <h4 style={styles.timelineTitle}>Verification Progress</h4>
            <div style={styles.stepsList}>
              {claimDetails.steps.map((item) => {
                const isDone = item.status === "Completed";
                return (
                  <div key={item.step} style={styles.stepRow}>
                    <div
                      style={{
                        ...styles.circle,
                        backgroundColor: isDone ? "#16a34a" : "#f59e0b",
                      }}
                    >
                      {isDone ? "✓" : item.step}
                    </div>
                    <div style={styles.stepContent}>
                      <div style={styles.stepHeader}>
                        <span style={styles.stepName}>{item.title}</span>
                        <span
                          style={{
                            ...styles.stepTag,
                            color: isDone ? "#16a34a" : "#d97706",
                          }}
                        >
                          {item.status}
                        </span>
                      </div>
                      <span style={styles.stepTime}>{item.time}</span>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

const styles = {
  container: {
    maxWidth: "700px",
    margin: "30px auto",
    padding: "25px",
    backgroundColor: "#ffffff",
    borderRadius: "10px",
    boxShadow: "0 4px 12px rgba(0,0,0,0.08)",
    fontFamily: "Arial, sans-serif",
  },
  heading: { margin: "0 0 6px 0", color: "#0f172a" },
  subtext: { margin: "0 0 20px 0", color: "#64748b", fontSize: "14px" },
  searchForm: { display: "flex", gap: "10px", marginBottom: "24px" },
  input: {
    flex: 1,
    padding: "11px 14px",
    borderRadius: "6px",
    border: "1px solid #cbd5e1",
    fontSize: "14px",
  },
  button: {
    padding: "11px 22px",
    backgroundColor: "#2563eb",
    color: "#ffffff",
    border: "none",
    borderRadius: "6px",
    fontSize: "14px",
    fontWeight: "bold",
    cursor: "pointer",
  },
  resultSection: { display: "flex", flexDirection: "column", gap: "18px" },
  summaryCard: {
    padding: "18px",
    backgroundColor: "#f8fafc",
    borderRadius: "8px",
    border: "1px solid #e2e8f0",
  },
  summaryHeader: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    flexWrap: "wrap",
    gap: "8px",
    marginBottom: "14px",
  },
  claimTitle: { margin: 0, fontSize: "17px", color: "#0f172a" },
  statusBadge: {
    backgroundColor: "#fef3c7",
    color: "#92400e",
    padding: "5px 12px",
    borderRadius: "14px",
    fontSize: "12px",
    fontWeight: "bold",
  },
  metaGrid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
    gap: "10px",
    fontSize: "14px",
    color: "#334155",
    marginBottom: "14px",
  },
  aiNote: {
    padding: "10px 12px",
    backgroundColor: "#eff6ff",
    borderLeft: "4px solid #2563eb",
    borderRadius: "4px",
    fontSize: "13px",
    color: "#1e40af",
  },
  timelineCard: {
    padding: "18px",
    borderRadius: "8px",
    border: "1px solid #e2e8f0",
  },
  timelineTitle: { margin: "0 0 16px 0", fontSize: "15px", color: "#0f172a" },
  stepsList: { display: "flex", flexDirection: "column", gap: "16px" },
  stepRow: { display: "flex", alignItems: "flex-start", gap: "12px" },
  circle: {
    width: "28px",
    height: "28px",
    borderRadius: "50%",
    color: "#ffffff",
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    fontSize: "13px",
    fontWeight: "bold",
    flexShrink: 0,
  },
  stepContent: { flex: 1 },
  stepHeader: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    gap: "8px",
  },
  stepName: { fontSize: "14px", fontWeight: "bold", color: "#1e293b" },
  stepTag: { fontSize: "12px", fontWeight: "bold" },
  stepTime: { fontSize: "12px", color: "#64748b" },
};
