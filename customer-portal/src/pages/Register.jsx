import React, { useState } from "react";
import "./Register.css";

export default function Register({ onRegisterSuccess, onSwitchToLogin }) {
  const [formData, setFormData] = useState({
    fullName: "",
    email: "",
    phone: "",
    vehicleNumber: "",
    policyNumber: "",
    password: "",
    confirmPassword: "",
  });

  const [error, setError] = useState("");

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    setError("");

    if (formData.password.length < 6) {
      setError("Password must be at least 6 characters long.");
      return;
    }

    if (formData.password !== formData.confirmPassword) {
      setError("Passwords do not match.");
      return;
    }

    const newCustomer = {
      name: formData.fullName,
      email: formData.email,
      phone: formData.phone,
      vehicleNumber: formData.vehicleNumber.toUpperCase(),
      policyNumber: formData.policyNumber.toUpperCase(),
      registeredAt: new Date().toISOString(),
    };

    localStorage.setItem("claimwise_user", JSON.stringify(newCustomer));

    if (onRegisterSuccess) {
      onRegisterSuccess(newCustomer);
    } else {
      alert("Account Registered Successfully!");
    }
  };

  return (
    <div className="register-wrapper">
      <div className="register-card">
        <div className="register-header">
          <h2 className="register-brand">ClaimWise AI</h2>
          <p className="register-subtitle">Create Your Customer Portal Account</p>
        </div>

        {error && <div className="register-error">{error}</div>}

        <form onSubmit={handleSubmit} className="register-form">
          <div className="reg-group">
            <label>Full Name *</label>
            <input
              type="text"
              name="fullName"
              placeholder="e.g., Arun Kumar"
              value={formData.fullName}
              onChange={handleChange}
              required
            />
          </div>

          <div className="reg-row">
            <div className="reg-group">
              <label>Email Address *</label>
              <input
                type="email"
                name="email"
                placeholder="arun@example.com"
                value={formData.email}
                onChange={handleChange}
                required
              />
            </div>

            <div className="reg-group">
              <label>Mobile Number *</label>
              <input
                type="tel"
                name="phone"
                placeholder="9876543210"
                value={formData.phone}
                onChange={handleChange}
                required
              />
            </div>
          </div>

          <div className="reg-row">
            <div className="reg-group">
              <label>Vehicle Reg. Number *</label>
              <input
                type="text"
                name="vehicleNumber"
                placeholder="TN 09 AB 1234"
                value={formData.vehicleNumber}
                onChange={handleChange}
                required
              />
            </div>

            <div className="reg-group">
              <label>Policy Number *</label>
              <input
                type="text"
                name="policyNumber"
                placeholder="POL-2026-8849"
                value={formData.policyNumber}
                onChange={handleChange}
                required
              />
            </div>
          </div>

          <div className="reg-row">
            <div className="reg-group">
              <label>Password *</label>
              <input
                type="password"
                name="password"
                placeholder="Min 6 characters"
                value={formData.password}
                onChange={handleChange}
                required
              />
            </div>

            <div className="reg-group">
              <label>Confirm Password *</label>
              <input
                type="password"
                name="confirmPassword"
                placeholder="Re-enter password"
                value={formData.confirmPassword}
                onChange={handleChange}
                required
              />
            </div>
          </div>

          <button type="submit" className="register-btn">
            Create Account
          </button>
        </form>

        <div className="register-footer">
          <span>Already registered?</span>
          <button
            type="button"
            onClick={() => onSwitchToLogin && onSwitchToLogin()}
            className="login-link-btn"
          >
            Sign in here
          </button>
        </div>
      </div>
    </div>
  );
}
