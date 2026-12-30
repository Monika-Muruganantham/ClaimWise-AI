import React, { useState, useEffect } from "react";

export default function VehiclePolicy({ onSaveSuccess }) {
  const [details, setDetails] = useState({
    vehicleRegNo: "",
    makeModel: "",
    fuelType: "Petrol",
    manufactureYear: "",
    chassisNo: "",
    engineNo: "",
    policyNumber: "",
    insuranceProvider: "",
    coverageType: "Comprehensive",
    idvAmount: "",
    policyStartDate: "",
    policyEndDate: "",
  });

  const [savedBanner, setSavedBanner] = useState("");

  useEffect(() => {
    const saved = localStorage.getItem("claimwise_vehicle_policy");
    if (saved) {
      setDetails(JSON.parse(saved));
    }
  }, []);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setDetails((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    const formattedData = {
      ...details,
      vehicleRegNo: details.vehicleRegNo.toUpperCase(),
      policyNumber: details.policyNumber.toUpperCase(),
      chassisNo: details.chassisNo.toUpperCase(),
    };

    localStorage.setItem("claimwise_vehicle_policy", JSON.stringify(formattedData));
    setDetails(formattedData);
    setSavedBanner("Vehicle and Policy details saved successfully!");

    if (onSaveSuccess) onSaveSuccess(formattedData);
    setTimeout(() => setSavedBanner(""), 4000);
  };

  return (
    <div style={styles.container}>
      <h2 style={styles.heading}>Vehicle & Insurance Policy Details</h2>
      <p style={styles.subtext}>
        Provide accurate vehicle and active policy details for automated OCR cross-verification.
      </p>

      {savedBanner && <div style={styles.successBox}>{savedBanner}</div>}

      <form onSubmit={handleSubmit} style={styles.form}>
        {/* Section 1: Vehicle Details */}
        <h3 style={styles.sectionTitle}>1. Vehicle Information</h3>
        <div style={styles.grid}>
          <div style={styles.field}>
            <label style={styles.label}>Registration Number *</label>
            <input
              type="text"
              name="vehicleRegNo"
              placeholder="e.g., TN 09 AB 1234"
              value={details.vehicleRegNo}
              onChange={handleChange}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Make & Model *</label>
            <input
              type="text"
              name="makeModel"
              placeholder="e.g., Maruti Suzuki Baleno Alpha"
              value={details.makeModel}
              onChange={handleChange}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Fuel Type *</label>
            <select
              name="fuelType"
              value={details.fuelType}
              onChange={handleChange}
              style={styles.input}
            >
              <option value="Petrol">Petrol</option>
              <option value="Diesel">Diesel</option>
              <option value="Electric (EV)">Electric (EV)</option>
              <option value="CNG / Hybrid">CNG / Hybrid</option>
            </select>
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Manufacturing Year *</label>
            <input
              type="number"
              name="manufactureYear"
              placeholder="e.g., 2023"
              min="1995"
              max="2026"
              value={details.manufactureYear}
              onChange={handleChange}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Chassis / VIN Number *</label>
            <input
              type="text"
              name="chassisNo"
              placeholder="17-character Chassis Number"
              value={details.chassisNo}
              onChange={handleChange}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Engine Number *</label>
            <input
              type="text"
              name="engineNo"
              placeholder="Engine Serial Number"
              value={details.engineNo}
              onChange={handleChange}
              required
              style={styles.input}
            />
          </div>
        </div>

        {/* Section 2: Policy Details */}
        <h3 style={styles.sectionTitle}>2. Insurance Policy Information</h3>
        <div style={styles.grid}>
          <div style={styles.field}>
            <label style={styles.label}>Policy Number *</label>
            <input
              type="text"
              name="policyNumber"
              placeholder="e.g., POL-2026-992140"
              value={details.policyNumber}
              onChange={handleChange}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Insurance Company *</label>
            <input
              type="text"
              name="insuranceProvider"
              placeholder="e.g., ICICI Lombard / New India Assurance"
              value={details.insuranceProvider}
              onChange={handleChange}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Policy Coverage Type *</label>
            <select
              name="coverageType"
              value={details.coverageType}
              onChange={handleChange}
              style={styles.input}
            >
              <option value="Comprehensive">Comprehensive (Own Damage + TP)</option>
              <option value="Zero-Depreciation">Zero-Depreciation Bumper-to-Bumper</option>
              <option value="Third-Party">Third-Party Liability Only</option>
            </select>
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Insured Declared Value (IDV in ₹) *</label>
            <input
              type="number"
              name="idvAmount"
              placeholder="e.g., 650000"
              value={details.idvAmount}
              onChange={handleChange}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Policy Start Date *</label>
            <input
              type="date"
              name="policyStartDate"
              value={details.policyStartDate}
              onChange={handleChange}
              required
              style={styles.input}
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Policy Expiry Date *</label>
            <input
              type="date"
              name="policyEndDate"
              value={details.policyEndDate}
              onChange={handleChange}
              required
              style={styles.input}
            />
          </div>
        </div>

        <button type="submit" style={styles.button}>
          Save Vehicle & Policy Details
        </button>
      </form>
    </div>
  );
}

const styles = {
  container: {
    maxWidth: "760px",
    margin: "30px auto",
    padding: "28px",
    backgroundColor: "#ffffff",
    borderRadius: "10px",
    boxShadow: "0 4px 12px rgba(0,0,0,0.08)",
    fontFamily: "Arial, sans-serif",
  },
  heading: { margin: "0 0 6px 0", color: "#0f172a" },
  subtext: { margin: "0 0 20px 0", color: "#64748b", fontSize: "14px" },
  successBox: {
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
    gridTemplateColumns: "repeat(auto-fit, minmax(290px, 1fr))",
    gap: "14px",
  },
  field: { display: "flex", flexDirection: "column", gap: "5px" },
  label: { fontSize: "13px", fontWeight: "bold", color: "#334155" },
  input: {
    padding: "10px 12px",
    borderRadius: "6px",
    border: "1px solid #cbd5e1",
    fontSize: "14px",
    backgroundColor: "#ffffff",
  },
  button: {
    marginTop: "12px",
    padding: "12px",
    backgroundColor: "#2563eb",
    color: "#ffffff",
    border: "none",
    borderRadius: "6px",
    fontSize: "15px",
    fontWeight: "bold",
    cursor: "pointer",
  },
};
