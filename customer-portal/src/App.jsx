import React, { useState, useEffect } from "react";
import "./App.css";

import Navbar from "./Components/Navbar";
import Footer from "./Components/Footer";

import Home from "./pages/Home";
import Dashboard from "./pages/Dashboard";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Profile from "./pages/Profile";
import VehiclePolicy from "./pages/VehiclePolicy";
import ClaimForm from "./pages/ClaimForm";
import UploadDocument from "./pages/UploadDocument";
import TrackClaim from "./pages/TrackClaim";

export default function App() {
  const [activePage, setActivePage] = useState("home");
  const [user, setUser] = useState(null);

  useEffect(() => {
    const savedUser = localStorage.getItem("claimwise_user");
    if (savedUser) {
      setUser(JSON.parse(savedUser));
    }
  }, []);

  const handleAuthSuccess = (userData) => {
    setUser(userData);
    setActivePage("dashboard");
  };

  const handleLogout = () => {
    localStorage.removeItem("claimwise_user");
    setUser(null);
    setActivePage("home");
  };

  return (
    <div className="app-shell">
      <Navbar
        activePage={activePage}
        setActivePage={setActivePage}
        user={user}
        onLogout={handleLogout}
      />

      <main className="main-content">
        {activePage === "home" && <Home onNavigate={setActivePage} />}

        {activePage === "dashboard" && (
          <Dashboard onNewClaimClick={() => setActivePage("new-claim")} />
        )}

        {activePage === "login" && (
          <div>
            <Login onLoginSuccess={handleAuthSuccess} />
            <div className="auth-switch-bar">
              <span>New to ClaimWise AI? </span>
              <button
                onClick={() => setActivePage("register")}
                className="link-btn"
              >
                Create a Customer Account
              </button>
            </div>
          </div>
        )}

        {activePage === "register" && (
          <Register
            onRegisterSuccess={handleAuthSuccess}
            onSwitchToLogin={() => setActivePage("login")}
          />
        )}

        {activePage === "new-claim" && <ClaimForm />}

        {activePage === "upload-docs" && <UploadDocument />}

        {activePage === "track" && <TrackClaim />}

        {activePage === "vehicle-policy" && <VehiclePolicy />}

        {activePage === "profile" && <Profile />}
      </main>

      <Footer />
    </div>
  );
}
