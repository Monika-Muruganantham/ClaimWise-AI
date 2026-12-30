import React, { useState } from "react";

export default function UploadDocument() {
  const [files, setFiles] = useState({
    policyDoc: null,
    claimForm: null,
    repairInvoice: null,
    accidentReport: null,
  });
  const [status, setStatus] = useState("");

  const handleFileChange = (e) => {
    const { name, files: selected } = e.target;
    if (selected && selected[0]) {
      setFiles((prev) => ({ ...prev, [name]: selected[0] }));
    }
  };

  const handleUpload = (e) => {
    e.preventDefault();
    setStatus("All 4 documents uploaded and sent to OCR Engine!");
  };

  return (
    <div style={{ maxWidth: "650px", margin: "30px auto", padding: "25px", backgroundColor: "#fff", borderRadius: "10px", boxShadow: "0 4px 12px rgba(0,0,0,0.08)", fontFamily: "Arial, sans-serif" }}>
      <h2 style={{ margin: "0 0 6px 0", color: "#0f172a" }}>Upload Claim Documents</h2>
      <p style={{ margin: "0 0 20px 0", color: "#64748b", fontSize: "14px" }}>
        Upload clear PDF, JPG, or PNG files for automated OCR verification.
      </p>

      <form onSubmit={handleUpload} style={{ display: "flex", flexDirection: "column", gap: "14px" }}>
        <div style={{ padding: "12px", backgroundColor: "#f8fafc", border: "1px dashed #94a3b8", borderRadius: "6px" }}>
          <label style={{ fontWeight: "bold", fontSize: "14px", display: "block", marginBottom: "6px" }}>1. Insurance Policy Copy *</label>
          <input type="file" name="policyDoc" onChange={handleFileChange} required />
        </div>

        <div style={{ padding: "12px", backgroundColor: "#f8fafc", border: "1px dashed #94a3b8", borderRadius: "6px" }}>
          <label style={{ fontWeight: "bold", fontSize: "14px", display: "block", marginBottom: "6px" }}>2. Signed Claim Form *</label>
          <input type="file" name="claimForm" onChange={handleFileChange} required />
        </div>

        <div style={{ padding: "12px", backgroundColor: "#f8fafc", border: "1px dashed #94a3b8", borderRadius: "6px" }}>
          <label style={{ fontWeight: "bold", fontSize: "14px", display: "block", marginBottom: "6px" }}>3. Garage Repair Invoice *</label>
          <input type="file" name="repairInvoice" onChange={handleFileChange} required />
        </div>

        <div style={{ padding: "12px", backgroundColor: "#f8fafc", border: "1px dashed #94a3b8", borderRadius: "6px" }}>
          <label style={{ fontWeight: "bold", fontSize: "14px", display: "block", marginBottom: "6px" }}>4. Accident Report / FIR *</label>
          <input type="file" name="accidentReport" onChange={handleFileChange} required />
        </div>

        <button type="submit" style={{ padding: "12px", backgroundColor: "#2563eb", color: "#fff", border: "none", borderRadius: "6px", fontSize: "15px", fontWeight: "bold", cursor: "pointer" }}>
          Upload & Verify Documents
        </button>
      </form>

      {status && (
        <div style={{ marginTop: "15px", padding: "12px", backgroundColor: "#dcfce7", color: "#166534", borderRadius: "6px", fontWeight: "bold" }}>
          {status}
        </div>
      )}
    </div>
  );
}
