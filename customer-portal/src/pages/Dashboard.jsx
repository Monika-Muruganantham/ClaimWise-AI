import React, { useState } from "react";

export default function Dashboard({ onNewClaimClick }) {
  // Sample claims data (Backend API connect aanadhum fetch panni replace pannikkalaam)
  const [claims] = useState([
    {
      id: "CLM-2026-101",
      date: "26 Dec 2026",
      vehicle: "TN 09 AB 1234",
      amount: "₹24,500",
      aiStatus: "Verified (Low Risk)",
      status: "Approved",
    },
    {
      id: "CLM-2026-104",
      date: "28 Dec 2026",
      vehicle: "TN 09 AB 1234",
      amount: "₹68,000",
      aiStatus: "Anomaly Flagged - Invoice Mismatch",
      status: "Under Review",
    },
    {
      id: "CLM-2025-892",
      date: "14 Nov 2025",
      vehicle: "TN 09 AB 1234",
      amount: "₹12,200",
      aiStatus: "Verified (Low Risk)",
      status: "Settled",
    },
  ]);

  const getStatusBadge = (status) => {
    if (status === "Approved" || status === "Settled") {
      return { ...styles.badge, backgroundColor: "#dcfce7", color: "#166534" };
    }
    return { ...styles.badge, backgroundColor: "#fef9c3", color: "#854d0e" };
  };

  return (
    <div style={styles.container}>
      {/* Header Section */}
      <div style={styles.headerRow}>
        <div>
          <h2 style={styles.title}>Customer Claim Dashboard</h2>
          <p style={styles.subtitle}>Overview of your vehicle insurance policies and claim status</p>
        </div>
        {onNewClaimClick && (
          <button onClick={onNewClaimClick} style={styles.newBtn}>
            + File New Claim
          </button>
        )}
      </div>

      {/* Top Summary Cards */}
      <div style={styles.statsGrid}>
        <div style={styles.statCard}>
          <span style={styles.statLabel}>Total Claims</span>
          <h3 style={styles.statValue}>{claims.length}</h3>
        </div>
        <div style={styles.statCard}>
          <span style={styles.statLabel}>Approved / Settled</span>
          <h3 style={{ ...styles.statValue, color: "#16a34a" }}>2</h3>
        </div>
        <div style={styles.statCard}>
          <span style={styles.statLabel}>Under AI / Human Review</span>
          <h3 style={{ ...styles.statValue, color: "#d97706" }}>1</h3>
        </div>
        <div style={styles.statCard}>
          <span style={styles.statLabel}>Active Policy</span>
          <h3 style={{ ...styles.statValue, color: "#2563eb", fontSize: "18px" }}>POL-2026-8849</h3>
        </div>
      </div>

      {/* Recent Claims Table */}
      <div style={styles.tableCard}>
        <h3 style={styles.tableTitle}>Recent Claim Submissions</h3>
        <div style={styles.tableWrapper}>
          <table style={styles.table}>
            <thead>
              <tr style={styles.theadRow}>
                <th style={styles.th}>Claim ID</th>
                <th style={styles.th}>Date</th>
                <th style={styles.th}>Vehicle</th>
                <th style={styles.th}>Claim Amount</th>
                <th style={styles.th}>AI Verification</th>
                <th style={styles.th}>Status</th>
              </tr>
            </thead>
            <tbody>
              {claims.map((claim) => (
                <tr key={claim.id} style={styles.tr}>
                  <td style={{ ...styles.td, fontWeight: "bold", color: "#1e293b" }}>{claim.id}</td>
                  <td style={styles.td}>{claim.date}</td>
                  <td style={styles.td}>{claim.vehicle}</td>
                  <td style={styles.td}>{claim.amount}</td>
                  <td style={styles.td}>{claim.aiStatus}</td>
                  <td style={styles.td}>
                    <span style={getStatusBadge(claim.status)}>{claim.status}</span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

const styles = {
  container: {
    maxWidth: "950px",
    margin: "25px auto",
    padding: "0 15px",
    fontFamily: "Arial, sans-serif",
  },
  headerRow: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: "20px",
    flexWrap: "wrap",
    gap: "10px",
  },
  title: { margin: "0 0 4px 0", color: "#0f172a" },
  subtitle: { margin: 0, color: "#64748b", fontSize: "14px" },
  newBtn: {
    backgroundColor: "#2563eb",
    color: "#ffffff",
    border: "none",
    padding: "10px 18px",
    borderRadius: "6px",
    fontSize: "14px",
    fontWeight: "bold",
    cursor: "pointer",
  },
  statsGrid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))",
    gap: "15px",
    marginBottom: "25px",
  },
  statCard: {
    backgroundColor: "#ffffff",
    padding: "18px",
    borderRadius: "8px",
    boxShadow: "0 2px 8px rgba(0,0,0,0.06)",
    border: "1px solid #e2e8f0",
  },
  statLabel: { fontSize: "13px", color: "#64748b", fontWeight: "bold" },
  statValue: { margin: "8px 0 0 0", fontSize: "24px", color: "#0f172a" },
  tableCard: {
    backgroundColor: "#ffffff",
    padding: "20px",
    borderRadius: "8px",
    boxShadow: "0 2px 8px rgba(0,0,0,0.06)",
    border: "1px solid #e2e8f0",
  },
  tableTitle: { margin: "0 0 15px 0", fontSize: "16px", color: "#0f172a" },
  tableWrapper: { overflowX: "auto" },
  table: { width: "100%", borderCollapse: "collapse", textAlign: "left" },
  theadRow: { backgroundColor: "#f8fafc", borderBottom: "2px solid #e2e8f0" },
  th: { padding: "12px", fontSize: "13px", color: "#475569" },
  tr: { borderBottom: "1px solid #f1f5f9" },
  td: { padding: "12px", fontSize: "14px", color: "#334155" },
  badge: {
    padding: "4px 10px",
    borderRadius: "12px",
    fontSize: "12px",
    fontWeight: "bold",
    display: "inline-block",
  },
};
