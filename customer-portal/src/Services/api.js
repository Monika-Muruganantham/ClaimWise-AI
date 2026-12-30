
const API_BASE_URL = "http://localhost:8000/api"; // Unga FastAPI / Flask backend URL

// Helper for handling API responses safely
async function handleResponse(response) {
  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(errorData.detail || errorData.message || `HTTP Error: ${response.status}`);
  }
  return response.json();
}

// 1. Customer Authentication (Login & Register)
export const loginCustomer = async (credentials) => {
  try {
    const response = await fetch(`${API_BASE_URL}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(credentials),
    });
    return await handleResponse(response);
  } catch (error) {
    console.warn("Backend offline, using local session:", error.message);
    return {
      success: true,
      user: { name: "Customer User", email: credentials.email },
      mode: "mock",
    };
  }
};

export const registerCustomer = async (userData) => {
  try {
    const response = await fetch(`${API_BASE_URL}/auth/register`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(userData),
    });
    return await handleResponse(response);
  } catch (error) {
    console.warn("Backend offline, using local registration:", error.message);
    return { success: true, user: userData, mode: "mock" };
  }
};

// 2. Save Vehicle & Policy Details
export const saveVehiclePolicy = async (policyDetails) => {
  try {
    const response = await fetch(`${API_BASE_URL}/customer/vehicle-policy`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(policyDetails),
    });
    return await handleResponse(response);
  } catch (error) {
    console.warn("Backend offline, saved locally:", error.message);
    localStorage.setItem("claimwise_vehicle_policy", JSON.stringify(policyDetails));
    return { success: true, message: "Saved locally (Mock mode)" };
  }
};

// 3. Submit New Claim + Accident Details + Documents (FormData)
export const submitNewClaim = async (claimFormData) => {
  try {
    const response = await fetch(`${API_BASE_URL}/claims/submit`, {
      method: "POST",
      body: claimFormData, // Content-Type header podakoodadhu, browser automatic-a boundary set pannum
    });
    return await handleResponse(response);
  } catch (error) {
    console.warn("Backend offline, returning mock claim ID:", error.message);
    return {
      success: true,
      claimId: `CLM-2026-${Math.floor(100 + Math.random() * 900)}`,
      status: "Submitted for OCR & AI Anomaly Check",
      mode: "mock",
    };
  }
};

// 4. Upload Additional / Required Claim Documents (OCR Pipeline)
export const uploadClaimDocuments = async (documentFormData) => {
  try {
    const response = await fetch(`${API_BASE_URL}/documents/upload`, {
      method: "POST",
      body: documentFormData,
    });
    return await handleResponse(response);
  } catch (error) {
    console.warn("Backend offline, mock upload success:", error.message);
    return {
      success: true,
      message: "Documents queued for OCR extraction (Mock mode)",
    };
  }
};

// 5. Track Specific Claim Status & AI Anomaly Findings
export const trackClaimById = async (claimId) => {
  try {
    const response = await fetch(`${API_BASE_URL}/claims/${encodeURIComponent(claimId)}`);
    return await handleResponse(response);
  } catch (error) {
    console.warn("Backend offline, returning demo tracking status:", error.message);
    return {
      claimId: claimId.toUpperCase(),
      policyNumber: "POL-2026-884920",
      vehicleNumber: "TN 09 AB 1234",
      submittedDate: "28 Dec 2026",
      estimatedAmount: "₹34,500",
      overallStatus: "Under Human Reviewer Assessment",
      aiSummary: "OCR verified. Anomaly engine flagged 0 high-risk issues.",
      steps: [
        { step: 1, title: "Claim & Documents Submitted", status: "Completed", time: "28 Dec 2026, 09:30 AM" },
        { step: 2, title: "OCR & Policy Verification", status: "Completed", time: "28 Dec 2026, 09:32 AM" },
        { step: 3, title: "AI Anomaly & Consistency Check", status: "Completed", time: "28 Dec 2026, 09:33 AM" },
        { step: 4, title: "Final Human Reviewer Decision", status: "In Progress", time: "Pending Approval" },
      ],
    };
  }
};

// 6. Get All Claims for Customer Dashboard
export const fetchCustomerClaims = async (email) => {
  try {
    const response = await fetch(`${API_BASE_URL}/claims/customer?email=${encodeURIComponent(email)}`);
    return await handleResponse(response);
  } catch (error) {
    console.warn("Backend offline, returning sample claims list:", error.message);
    return [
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
    ];
  }
};
