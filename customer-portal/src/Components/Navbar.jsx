import React from "react";

export default function Navbar({ activePage, setActivePage, user, onLogout }) {
  const navLinks = [
    { id: "home", label: "Home" },
    { id: "dashboard", label: "Dashboard" },
    { id: "new-claim", label: "New Claim" },
    { id: "upload-docs", label: "Upload Docs" },
    { id: "track", label: "Track Status" },
    { id: "vehicle-policy", label: "Vehicle & Policy" },
    { id: "profile", label: "Profile" },
  ];

  return (
    <header style={styles.navbar}>
      {/* Brand Logo */}
      <div style={styles.brand} onClick={() => setActivePage("home")}>
        <span style={styles.brandTitle}>ClaimWise AI</span>
        <span style={styles.brandBadge}>Customer Portal</span>
      </div>

      {/* Navigation Links */}
      <nav style={styles.menu}>
        {navLinks.map((link) => {
          const isActive = activePage === link.id;
          return (
            <button
              key={link.id}
              onClick={() => setActivePage(link.id)}
              style={isActive ? styles.activeItem : styles.navItem}
            >
              {link.label}
            </button>
          );
        })}

        {/* Auth Action Button */}
        {!user ? (
          <button
            onClick={() => setActivePage("login")}
            style={styles.loginBtn}
          >
            Login / Register
          </button>
        ) : (
          <button onClick={onLogout} style={styles.logoutBtn}>
            Logout ({user.name ? user.name.split(" ")[0] : "User"})
          </button>
        )}
      </nav>
    </header>
  );
}

const styles = {
  navbar: {
    backgroundColor: "#0f172a",
    color: "#ffffff",
    padding: "14px 28px",
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    flexWrap: "wrap",
    gap: "12px",
    boxShadow: "0 2px 8px rgba(0, 0, 0, 0.15)",
    position: "sticky",
    top: 0,
    zIndex: 100,
    fontFamily: "Arial, sans-serif",
  },
  brand: {
    display: "flex",
    alignItems: "center",
    gap: "10px",
    cursor: "pointer",
  },
  brandTitle: {
    fontSize: "21px",
    fontWeight: "bold",
    color: "#38bdf8",
  },
  brandBadge: {
    backgroundColor: "#1e293b",
    color: "#94a3b8",
    fontSize: "11px",
    padding: "3px 8px",
    borderRadius: "12px",
    border: "1px solid #334155",
  },
  menu: {
    display: "flex",
    alignItems: "center",
    flexWrap: "wrap",
    gap: "8px",
  },
  navItem: {
    background: "transparent",
    border: "none",
    color: "#cbd5e1",
    padding: "8px 12px",
    borderRadius: "6px",
    fontSize: "13px",
    fontWeight: "bold",
    cursor: "pointer",
  },
  activeItem: {
    backgroundColor: "#2563eb",
    border: "none",
    color: "#ffffff",
    padding: "8px 12px",
    borderRadius: "6px",
    fontSize: "13px",
    fontWeight: "bold",
    cursor: "pointer",
  },
  loginBtn: {
    backgroundColor: "#10b981",
    color: "#ffffff",
    border: "none",
    padding: "8px 14px",
    borderRadius: "6px",
    fontSize: "13px",
    fontWeight: "bold",
    cursor: "pointer",
    marginLeft: "6px",
  },
  logoutBtn: {
    backgroundColor: "#ef4444",
    color: "#ffffff",
    border: "none",
    padding: "8px 14px",
    borderRadius: "6px",
    fontSize: "13px",
    fontWeight: "bold",
    cursor: "pointer",
    marginLeft: "6px",
  },
};
