import React, { useState, useEffect } from 'react';
import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function HRDashboard({ user, onLogout }) {
  const [stats, setStats] = useState({});
  const [employees, setEmployees] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [statsRes, usersRes] = await Promise.all([
        axios.get(`${API_URL}/api/dashboard/stats`),
        axios.get(`${API_URL}/api/users`)
      ]);
      setStats(statsRes.data);
      setEmployees(usersRes.data);
    } catch (err) {
      console.error('Failed to fetch data:', err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading dashboard...</div>;
  }

  return (
    <div className="dashboard">
      <nav className="navbar">
        <h2>🎯 HR Admin Dashboard</h2>
        <div className="nav-right">
          <div className="user-info">
            <div className="name">{user.name}</div>
            <div className="role">{user.role}</div>
          </div>
          <button onClick={onLogout} className="btn-logout">Logout</button>
        </div>
      </nav>

      <div className="container">
        <div className="welcome-section">
          <h1>HR Command Center</h1>
          <p>Monitor and manage employee onboarding across the organization</p>
        </div>

        <div className="grid">
          <div className="stat-card">
            <div className="stat-number">{stats.active_onboarding || 0}</div>
            <div className="stat-label">Active Onboarding</div>
          </div>
          <div className="stat-card">
            <div className="stat-number">{stats.completed_tasks || 0}</div>
            <div className="stat-label">Tasks Completed</div>
          </div>
          <div className="stat-card">
            <div className="stat-number">{stats.documents_uploaded || 0}</div>
            <div className="stat-label">Documents Uploaded</div>
          </div>
        </div>

        <div className="card">
          <h3>👥 Employee Onboarding Status</h3>
          <table className="table">
            <thead>
              <tr>
                <th>Name</th>
                <th>Email</th>
                <th>Department</th>
                <th>Role</th>
                <th>Joining Date</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {employees.map(emp => (
                <tr key={emp.id}>
                  <td>{emp.name}</td>
                  <td>{emp.email}</td>
                  <td>{emp.department}</td>
                  <td>{emp.role}</td>
                  <td>{emp.joining_date}</td>
                  <td>
                    <span className={`status-badge ${emp.status}`}>
                      {emp.status}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <div className="grid">
          <div className="card">
            <h3>🎯 AI-Powered Features</h3>
            <ul style={{ lineHeight: '2', color: '#4a5568' }}>
              <li>✅ Smart task generation based on role/department</li>
              <li>✅ Document OCR and auto-validation</li>
              <li>✅ AI chatbot for employee queries</li>
              <li>✅ Real-time onboarding progress tracking</li>
              <li>✅ Automated compliance checks</li>
            </ul>
          </div>

          <div className="card">
            <h3>📊 Quick Insights</h3>
            <div style={{ marginTop: '20px' }}>
              <div style={{ marginBottom: '16px' }}>
                <div style={{ fontSize: '14px', color: '#718096', marginBottom: '4px' }}>
                  Onboarding Completion Rate
                </div>
                <div style={{ background: '#e2e8f0', height: '8px', borderRadius: '4px', overflow: 'hidden' }}>
                  <div style={{ 
                    background: '#667eea', 
                    height: '100%', 
                    width: '75%' 
                  }} />
                </div>
                <div style={{ fontSize: '12px', color: '#718096', marginTop: '4px' }}>75%</div>
              </div>

              <div style={{ marginBottom: '16px' }}>
                <div style={{ fontSize: '14px', color: '#718096', marginBottom: '4px' }}>
                  Document Upload Rate
                </div>
                <div style={{ background: '#e2e8f0', height: '8px', borderRadius: '4px', overflow: 'hidden' }}>
                  <div style={{ 
                    background: '#48bb78', 
                    height: '100%', 
                    width: '60%' 
                  }} />
                </div>
                <div style={{ fontSize: '12px', color: '#718096', marginTop: '4px' }}>60%</div>
              </div>

              <div>
                <div style={{ fontSize: '14px', color: '#718096', marginBottom: '4px' }}>
                  Average Time to Complete
                </div>
                <div style={{ fontSize: '24px', fontWeight: '700', color: '#1a202c' }}>8 days</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default HRDashboard;
