import React, { useState, useEffect } from "react";

export default function Profile() {
  const [isEditing, setIsEditing] = useState(true);
  const [savedMessage, setSavedMessage] = useState("");

  const [profileData, setProfileData] = useState({
    fullName: "",
    email: "",
    phone: "",
    address: "",
    vehicleRegNumber: "",
    vehicleMakeModel: "",
    vehicleYear: "",
    chassisNumber: "",
    policyNumber: "",
    insurerName: "",
    policyType: "Comprehensive",
    policyExpiry: "",
  });

  // Load saved profile or logged-in user details on mount
  useEffect(() => {
    const savedProfile = localStorage.getItem("claimwise_profile");
    const loggedUser = localStorage.getItem("claimwise_user");

    if (savedProfile) {
      setProfileData(JSON.parse(savedProfile));
      setIsEditing(false);
    } else if (loggedUser) {
      const user = JSON.parse(loggedUser);
      setProfileData((prev) => ({
        ...prev,
        fullName: user.name || "",
        email: user.email || "",
        phone: user.phone || "",
      }));
    }
  }, []);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setProfileData((prev) => ({ ...prev, [name]: value }));
  };

  const handleSave = (e) => {
    e.preventDefault();
    localStorage.setItem("claimwise_profile", JSON.stringify(profileData));
    setIsEditing(false);
    setSavedMessage("Customer, Vehicle & Policy details saved successfully!");
    setTimeout(() => setSavedMessage(""), 4000);
  };

  return (
    <div style={styles.container}>
      <div style={styles.headerRow}>
        <div>
          <h2 style={styles.heading}>Customer Profile & Policy Details</h2>
          <p style={styles.subtext}>
            Manage your personal contact, insured vehicle, and motor policy information
          </p>
        </div>
        {!isEditing && (
          <button onClick={() => setIsEditing(true)} style={styles.editBtn}>
            Edit Details
          </button>
        )}
      </div>

      {savedMessage && <div style={styles.successAlert}>{savedMessage}</div>}

      <form onSubmit={handleSave} style={styles.form}>
        {/* Section 1: Customer Personal Details */}
        <h3 style={styles.sectionTitle}>1. Personal Information</h3>
        <div style={styles.grid}>
          <div style={styles.field}>
            <label style={styles.label}>Full Name *</label>
            <input
              type="text"
              name="fullName"
              placeholder="e.g., Karthik Subramanian"
              value={profileData.fullName}
              onChange={handleChange}
              disabled={!isEditing}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Email Address *</label>
            <input
              type="email"
              name="email"
              placeholder="karthik@example.com"
              value={profileData.email}
              onChange={handleChange}
              disabled={!isEditing}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Phone Number *</label>
            <input
              type="tel"
              name="phone"
              placeholder="e.g., 9876543210"
              value={profileData.phone}
              onChange={handleChange}
              disabled={!isEditing}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>City / Address *</label>
            <input
              type="text"
              name="address"
              placeholder="e.g., Anna Nagar, Chennai"
              value={profileData.address}
              onChange={handleChange}
              disabled={!isEditing}
              required
              style={styles.input}
            />
          </div>
        </div>

        {/* Section 2: Vehicle Details */}
        <h3 style={styles.sectionTitle}>2. Vehicle Details</h3>
        <div style={styles.grid}>
          <div style={styles.field}>
            <label style={styles.label}>Vehicle Registration Number *</label>
            <input
              type="text"
              name="vehicleRegNumber"
              placeholder="e.g., TN 09 AB 1234"
              value={profileData.vehicleRegNumber}
              onChange={handleChange}
              disabled={!isEditing}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Make & Model *</label>
            <input
              type="text"
              name="vehicleMakeModel"
              placeholder="e.g., Hyundai Creta SX"
              value={profileData.vehicleMakeModel}
              onChange={handleChange}
              disabled={!isEditing}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Manufacturing Year *</label>
            <input
              type="number"
              name="vehicleYear"
              placeholder="e.g., 2023"
              value={profileData.vehicleYear}
              onChange={handleChange}
              disabled={!isEditing}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Chassis / VIN Number *</label>
            <input
              type="text"
              name="chassisNumber"
              placeholder="17-character VIN"
              value={profileData.chassisNumber}
              onChange={handleChange}
              disabled={!isEditing}
              required
              style={styles.input}
            />
          </div>
        </div>

        {/* Section 3: Insurance Policy Details */}
        <h3 style={styles.sectionTitle}>3. Motor Policy Details</h3>
        <div style={styles.grid}>
          <div style={styles.field}>
            <label style={styles.label}>Policy Number *</label>
            <input
              type="text"
              name="policyNumber"
              placeholder="e.g., POL-2026-884920"
              value={profileData.policyNumber}
              onChange={handleChange}
              disabled={!isEditing}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Insurance Provider *</label>
            <input
              type="text"
              name="insurerName"
              placeholder="e.g., HDFC ERGO / ICICI Lombard"
              value={profileData.insurerName}
              onChange={handleChange}
              disabled={!isEditing}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Coverage Type *</label>
            <select
              name="policyType"
              value={profileData.policyType}
              onChange={handleChange}
              disabled={!isEditing}
              style={styles.input}
            >
              <option value="Comprehensive">Comprehensive Cover</option>
              <option value="Third-Party">Third-Party Liability</option>
              <option value="Zero-Depreciation">Zero-Depreciation Add-On</option>
            </select>
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Policy Valid Until *</label>
            <input
              type="date"
              name="policyExpiry"
              value={profileData.policyExpiry}
              onChange={handleChange}
              disabled={!isEditing}
              required
              style={styles.input}
            />
          </div>
        </div>

        {isEditing && (
          <button type="submit" style={styles.saveBtn}>
            Save Profile & Policy Details
          </button>
        )}
      </form>
    </div>
  );
}

const styles = {
  container: {
    maxWidth: "750px",
    margin: "30px auto",
    padding: "28px",
    backgroundColor: "#ffffff",
    borderRadius: "10px",
    boxShadow: "0 4px 12px rgba(0,0,0,0.08)",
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
  heading: { margin: "0 0 4px 0", color: "#0f172a" },
  subtext: { margin: 0, color: "#64748b", fontSize: "14px" },
  editBtn: {
    padding: "8px 16px",
    backgroundColor: "#f1f5f9",
    color: "#1e293b",
    border: "1px solid #cbd5e1",
    borderRadius: "6px",
    fontWeight: "bold",
    cursor: "pointer",
  },
  successAlert: {
    padding: "12px",
    backgroundColor: "#dcfce7",
    color: "#166534",
    borderRadius: "6px",
    marginBottom: "18px",
    fontSize: "14px",
    fontWeight: "bold",
  },
  form: { display: "flex", flexDirection: "column", gap: "16px" },
  sectionTitle: {
    margin: "10px 0 4px 0",
    fontSize: "16px",
    color: "#1e293b",
    borderBottom: "1px solid #e2e8f0",
    paddingBottom: "6px",
  },
  grid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(280px, 1fr))",
    gap: "14px",
  },
  field: { display: "flex", flexDirection: "column", gap: "5px" },
  label: { fontSize: "13px", fontWeight: "bold", color: "#334155" },
  input: {
    padding: "10px",
    borderRadius: "6px",
    border: "1px solid #cbd5e1",
    fontSize: "14px",
    backgroundColor: "#ffffff",
  },
  saveBtn: {
    marginTop: "12px",
    padding: "12px",
    backgroundColor: "#2563eb",
    color: "#ffffff",
    border: "none",
    borderRadius: "6px",
    fontSize: "15px",
    fontWeight: "bold",
  }
}