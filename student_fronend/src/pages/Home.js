import React from "react";
import { Link } from "react-router-dom";

function Home() {
  return (
    <div style={{ textAlign: "center", marginTop: "50px" }}>
      <h1>🎓 Student Management System</h1>
      <p>Welcome to the Student Management System</p>

      <div style={{ marginTop: "30px" }}>
        <Link to="/students">
          <button style={buttonStyle}>View Students</button>
        </Link>

        <Link to="/add" style={{ marginLeft: "10px" }}>
          <button style={buttonStyle}>Add Student</button>
        </Link>

        <Link to="/login" style={{ marginLeft: "10px" }}>
          <button style={buttonStyle}>Login</button>
        </Link>
      </div>
    </div>
  );
}

const buttonStyle = {
  padding: "10px 20px",
  fontSize: "16px",
  cursor: "pointer",
  backgroundColor: "#4CAF50",
  color: "white",
  border: "none",
  borderRadius: "5px",
};

export default Home;