import React from "react";

export default function Footer() {
  return (
    <footer style={styles.footer}>
      <div style={styles.container}>
        <div style={styles.topRow}>
          <div>
            <strong style={styles.brand}>ClaimWise AI</strong>
            <p style={styles.desc}>
              Explainable Motor Insurance Claim Verification & Anomaly Detection System
            </p>
          </div>
          <div style={styles.badge}>
            Human-in-the-Loop AI Verification
          </div>
        </div>

        <div style={styles.bottomRow}>
          <span>© 2026 ClaimWise AI • Customer Portal</span>
          <span>Powered by React.js, OCR & Explainable Anomaly Engine</span>
        </div>
      </div>
    </footer>
  );
}

const styles = {
  footer: {
    backgroundColor: "#0f172a",
    color: "#94a3b8",
    padding: "22px 28px",
    marginTop: "auto",
    fontFamily: "Arial, sans-serif",
    borderTop: "1px solid #1e293b",
  },
  container: {
    maxWidth: "1100px",
    margin: "0 auto",
    display: "flex",
    flexDirection: "column",
    gap: "14px",
  },
  topRow: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    flexWrap: "wrap",
    gap: "10px",
    borderBottom: "1px solid #1e293b",
    paddingBottom: "12px",
  },
  brand: {
    color: "#38bdf8",
    fontSize: "16px",
  },
  desc: {
    margin: "4px 0 0 0",
    fontSize: "13px",
    color: "#cbd5e1",
  },
  badge: {
    backgroundColor: "#1e293b",
    color: "#34d399",
    fontSize: "12px",
    fontWeight: "bold",
    padding: "5px 12px",
    borderRadius: "14px",
    border: "1px solid #334155",
  },
  bottomRow: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    flexWrap: "wrap",
    gap: "8px",
    fontSize: "12px",
  },
};
