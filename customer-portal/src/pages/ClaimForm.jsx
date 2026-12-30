import React, { useState } from "react";

export default function ClaimForm() {
  const [formData, setFormData] = useState({
    policyNumber: "",
    vehicleNumber: "",
    accidentDate: "",
    accidentTime: "",
    accidentLocation: "",
    claimAmount: "",
    description: "",
  });

  const [documents, setDocuments] = useState({
    policyCopy: null,
    claimFormDoc: null,
    repairInvoice: null,
    accidentReport: null,
  });

  const [statusMessage, setStatusMessage] = useState("");

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleFileChange = (e) => {
    const { name, files } = e.target;
    if (files && files[0]) {
      setDocuments((prev) => ({ ...prev, [name]: files[0] }));
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    setStatusMessage("Claim submitted successfully! Claim ID: CLM-2026-105");
  };

  return (
    <div style={{ maxWidth: "650px", margin: "30px auto", padding: "25px", backgroundColor: "#fff", borderRadius: "10px", boxShadow: "0 4px 12px rgba(0,0,0,0.08)", fontFamily: "Arial, sans-serif" }}>
      <h2 style={{ margin: "0 0 6px 0", color: "#0f172a" }}>New Motor Insurance Claim</h2>
      <p style={{ margin: "0 0 20px 0", color: "#64748b", fontSize: "14px" }}>
        Fill in the accident details and upload all 4 required documents.
      </p>

      <form onSubmit={handleSubmit} style={{ display: "flex", flexDirection: "column", gap: "14px" }}>
        <div style={{ display: "flex", gap: "12px" }}>
          <input type="text" name="policyNumber" placeholder="Policy Number (e.g., POL-987654)" value={formData.policyNumber} onChange={handleInputChange} required style={{ flex: 1, padding: "10px", borderRadius: "6px", border: "1px solid #cbd5e1" }} />
          <input type="text" name="vehicleNumber" placeholder="Vehicle Number (e.g., TN 09 AB 1234)" value={formData.vehicleNumber} onChange={handleInputChange} required style={{ flex: 1, padding: "10px", borderRadius: "6px", border: "1px solid #cbd5e1" }} />
        </div>

        <div style={{ display: "flex", gap: "12px" }}>
          <input type="date" name="accidentDate" value={formData.accidentDate} onChange={handleInputChange} required style={{ flex: 1, padding: "10px", borderRadius: "6px", border: "1px solid #cbd5e1" }} />
          <input type="time" name="accidentTime" value={formData.accidentTime} onChange={handleInputChange} required style={{ flex: 1, padding: "10px", borderRadius: "6px", border: "1px solid #cbd5e1" }} />
        </div>

        <input type="text" name="accidentLocation" placeholder="Accident Location" value={formData.accidentLocation} onChange={handleInputChange} required style={{ padding: "10px", borderRadius: "6px", border: "1px solid #cbd5e1" }} />
        <input type="number" name="claimAmount" placeholder="Estimated Repair Amount (₹)" value={formData.claimAmount} onChange={handleInputChange} required style={{ padding: "10px", borderRadius: "6px", border: "1px solid #cbd5e1" }} />
        <textarea name="description" placeholder="Describe how the accident happened..." rows="3" value={formData.description} onChange={handleInputChange} required style={{ padding: "10px", borderRadius: "6px", border: "1px solid #cbd5e1" }} />

        <label style={{ fontSize: "13px", fontWeight: "bold" }}>Policy Copy: <input type="file" name="policyCopy" onChange={handleFileChange} required /></label>
        <label style={{ fontSize: "13px", fontWeight: "bold" }}>Claim Form: <input type="file" name="claimFormDoc" onChange={handleFileChange} required /></label>
        <label style={{ fontSize: "13px", fontWeight: "bold" }}>Repair Invoice: <input type="file" name="repairInvoice" onChange={handleFileChange} required /></label>
        <label style={{ fontSize: "13px", fontWeight: "bold" }}>Accident Report / FIR: <input type="file" name="accidentReport" onChange={handleFileChange} required /></label>

        <button type="submit" style={{ marginTop: "8px", padding: "12px", backgroundColor: "#2563eb", color: "#fff", border: "none", borderRadius: "6px", fontSize: "15px", fontWeight: "bold", cursor: "pointer" }}>
          Submit Claim
        </button>
      </form>

      {statusMessage && (
        <div style={{ marginTop: "15px", padding: "12px", backgroundColor: "#dcfce7", color: "#166534", borderRadius: "6px", fontWeight: "bold" }}>
          {statusMessage}
        </div>
      )}
    </div>
  );
}
