import React from "react";

export default function Home({ onNavigate }) {
  return (
    <div style={styles.page}>
      {/* Hero Section */}
      <section style={styles.hero}>
        <span style={styles.pill}>Explainable AI • Motor Insurance Verification</span>
        <h1 style={styles.heroTitle}>ClaimWise AI</h1>
        <p style={styles.heroSubtitle}>
          Automated document verification, policy cross-checking, and anomaly detection
          for motor insurance claims — built to assist human reviewers with transparent evidence.
        </p>

        <div style={styles.ctaGroup}>
          <button
            onClick={() => onNavigate && onNavigate("new-claim")}
            style={styles.primaryBtn}
          >
            File a New Claim
          </button>
          <button
            onClick={() => onNavigate && onNavigate("dashboard")}
            style={styles.secondaryBtn}
          >
            Go to Customer Portal
          </button>
        </div>
      </section>

      {/* Core System Features */}
      <section style={styles.featuresSection}>
        <h2 style={styles.sectionHeading}>How ClaimWise AI Works</h2>
        <div style={styles.grid}>
          <div style={styles.card}>
            <div style={styles.stepBadge}>01</div>
            <h3 style={styles.cardTitle}>Easy Claim & Document Upload</h3>
            <p style={styles.cardText}>
              Customers submit accident details along with policy copies, repair invoices,
              and accident reports through a guided portal.
            </p>
          </div>

          <div style={styles.card}>
            <div style={styles.stepBadge}>02</div>
            <h3 style={styles.cardTitle}>OCR & Policy Verification</h3>
            <p style={styles.cardText}>
              Extracts key fields from uploaded PDFs and images to verify policy validity,
              vehicle registration, and coverage limits.
            </p>
          </div>

          <div style={styles.card}>
            <div style={styles.stepBadge}>03</div>
            <h3 style={styles.cardTitle}>Explainable Anomaly Detection</h3>
            <p style={styles.cardText}>
              Flags duplicate claims, unusual repair costs, or mismatched dates with clear,
              human-readable reasons and evidence.
            </p>
          </div>

          <div style={styles.card}>
            <div style={styles.stepBadge}>04</div>
            <h3 style={styles.cardTitle}>Human-in-the-Loop Decision</h3>
            <p style={styles.cardText}>
              AI provides structured risk insights while trained insurance reviewers always
              make the final claim approval decision.
            </p>
          </div>
        </div>
      </section>
    </div>
  );
}

const styles = {
  page: {
    fontFamily: "Arial, sans-serif",
    color: "#0f172a",
    backgroundColor: "#f8fafc",
    minHeight: "100vh",
  },
  hero: {
    backgroundColor: "#0f172a",
    color: "#ffffff",
    textAlign: "center",
    padding: "65px 20px",
  },
  pill: {
    display: "inline-block",
    backgroundColor: "#1e293b",
    color: "#38bdf8",
    padding: "6px 14px",
    borderRadius: "20px",
    fontSize: "12px",
    fontWeight: "bold",
    marginBottom: "16px",
    border: "1px solid #334155",
  },
  heroTitle: {
    fontSize: "40px",
    margin: "0 0 14px 0",
    letterSpacing: "-0.5px",
  },
  heroSubtitle: {
    maxWidth: "680px",
    margin: "0 auto 28px auto",
    fontSize: "16px",
    lineHeight: "1.6",
    color: "#cbd5e1",
  },
  ctaGroup: {
    display: "flex",
    justifyContent: "center",
    gap: "14px",
    flexWrap: "wrap",
  },
  primaryBtn: {
    backgroundColor: "#2563eb",
    color: "#ffffff",
    border: "none",
    padding: "12px 24px",
    borderRadius: "6px",
    fontSize: "15px",
    fontWeight: "bold",
    cursor: "pointer",
  },
  secondaryBtn: {
    backgroundColor: "transparent",
    color: "#ffffff",
    border: "1px solid #475569",
    padding: "12px 24px",
    borderRadius: "6px",
    fontSize: "15px",
    fontWeight: "bold",
    cursor: "pointer",
  },
  featuresSection: {
    maxWidth: "1000px",
    margin: "45px auto",
    padding: "0 20px",
  },
  sectionHeading: {
    textAlign: "center",
    fontSize: "24px",
    marginBottom: "30px",
    color: "#1e293b",
  },
  grid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
    gap: "20px",
  },
  card: {
    backgroundColor: "#ffffff",
    padding: "22px",
    borderRadius: "10px",
    boxShadow: "0 2px 10px rgba(0,0,0,0.05)",
    border: "1px solid #e2e8f0",
  },
  stepBadge: {
    display: "inline-block",
    backgroundColor: "#eff6ff",
    color: "#2563eb",
    fontWeight: "bold",
    fontSize: "13px",
    padding: "4px 10px",
    borderRadius: "6px",
    marginBottom: "12px",
  },
  cardTitle: {
    margin: "0 0 8px 0",
    fontSize: "16px",
    color: "#0f172a",
  },
  cardText: {
    margin: 0,
    fontSize: "14px",
    lineHeight: "1.5",
    color: "#475569",
  },
};
