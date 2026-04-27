import React, { useState, useEffect } from 'react';
import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function EmployeeDashboard({ user, onLogout }) {
  const [tasks, setTasks] = useState([]);
  const [documents, setDocuments] = useState([]);
  const [chatMessages, setChatMessages] = useState([]);
  const [chatInput, setChatInput] = useState('');
  const [loading, setLoading] = useState(true);
  const [chatLoading, setChatLoading] = useState(false);
  const [uploadLoading, setUploadLoading] = useState(false);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [tasksRes, docsRes] = await Promise.all([
        axios.get(`${API_URL}/api/tasks/${user.id}`),
        axios.get(`${API_URL}/api/documents/${user.id}`)
      ]);
      setTasks(tasksRes.data);
      setDocuments(docsRes.data);
    } catch (err) {
      console.error('Failed to fetch data:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleTaskToggle = async (taskId, currentStatus) => {
    const newStatus = currentStatus === 'completed' ? 'pending' : 'completed';
    try {
      await axios.post(`${API_URL}/api/tasks/update`, {
        task_id: taskId,
        status: newStatus
      });
      setTasks(tasks.map(t => 
        t.id === taskId ? { ...t, status: newStatus } : t
      ));
    } catch (err) {
      console.error('Failed to update task:', err);
    }
  };

  const handleChatSend = async () => {
    if (!chatInput.trim()) return;

    const userMessage = chatInput;
    setChatMessages([...chatMessages, { type: 'user', text: userMessage }]);
    setChatInput('');
    setChatLoading(true);

    try {
      const response = await axios.post(`${API_URL}/api/chat`, {
        message: userMessage,
        user_id: user.id
      });
      setChatMessages(prev => [...prev, { type: 'bot', text: response.data.response }]);
    } catch (err) {
      setChatMessages(prev => [...prev, { type: 'bot', text: 'Sorry, I encountered an error. Please try again.' }]);
    } finally {
      setChatLoading(false);
    }
  };

  const handleFileUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    setUploadLoading(true);
    const formData = new FormData();
    formData.append('file', file);
    formData.append('user_id', user.id);
    formData.append('doc_type', 'id_proof');

    try {
      const response = await axios.post(`${API_URL}/api/documents/upload`, formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      alert(`✅ Document uploaded successfully!\n\nExtracted text:\n${response.data.extracted_data}`);
      fetchData();
    } catch (err) {
      const errorMsg = err.response?.data?.detail || err.message || 'Unknown error';
      alert(`❌ Upload failed: ${errorMsg}\n\nMake sure:\n1. Tesseract OCR is installed\n2. File format is supported (PDF, PNG, JPG)\n3. Backend is running`);
      console.error('Upload error:', err);
    } finally {
      setUploadLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading your onboarding dashboard...</div>;
  }

  const completedTasks = tasks.filter(t => t.status === 'completed').length;
  const totalTasks = tasks.length;
  const progress = totalTasks > 0 ? Math.round((completedTasks / totalTasks) * 100) : 0;

  return (
    <div className="dashboard">
      <nav className="navbar">
        <h2>🚀 AI Onboarding Platform</h2>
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
          <h1>Welcome, {user.name}! 👋</h1>
          <p>You're {progress}% through your onboarding journey. Let's get you set up!</p>
        </div>

        <div className="grid">
          <div className="stat-card">
            <div className="stat-number">{completedTasks}/{totalTasks}</div>
            <div className="stat-label">Tasks Completed</div>
          </div>
          <div className="stat-card">
            <div className="stat-number">{documents.length}</div>
            <div className="stat-label">Documents Uploaded</div>
          </div>
          <div className="stat-card">
            <div className="stat-number">{progress}%</div>
            <div className="stat-label">Progress</div>
          </div>
        </div>

        <div className="grid">
          <div className="card">
            <h3>📋 Your Onboarding Tasks</h3>
            {tasks.map(task => (
              <div key={task.id} className={`task-item ${task.status === 'completed' ? 'completed' : ''}`}>
                <input
                  type="checkbox"
                  className="task-checkbox"
                  checked={task.status === 'completed'}
                  onChange={() => handleTaskToggle(task.id, task.status)}
                />
                <div className="task-content">
                  <div className="task-title">{task.title}</div>
                  <div className="task-desc">{task.description}</div>
                  <span className="task-badge">{task.category}</span>
                </div>
              </div>
            ))}
          </div>

          <div className="card">
            <h3>📄 Document Upload</h3>
            <label className="upload-area">
              <input type="file" accept=".pdf,.jpg,.jpeg,.png" onChange={handleFileUpload} />
              <div>
                {uploadLoading ? '⏳ Uploading...' : '📤 Click to upload documents'}
                <p style={{ fontSize: '12px', color: '#718096', marginTop: '8px' }}>
                  Upload ID proof, certificates, or any required documents
                </p>
              </div>
            </label>

            <div className="uploaded-docs">
              <strong>Uploaded Documents:</strong>
              {documents.length === 0 ? (
                <p style={{ color: '#718096', fontSize: '14px', marginTop: '8px' }}>No documents uploaded yet</p>
              ) : (
                documents.map(doc => (
                  <div key={doc.id} className="doc-item">
                    <span className="doc-name">{doc.filename}</span>
                    <span className="doc-status">{doc.status}</span>
                  </div>
                ))
              )}
            </div>
          </div>
        </div>

        <div className="card">
          <h3>💬 AI Assistant - Ask me anything!</h3>
          <div className="chat-container">
            <div className="chat-messages">
              {chatMessages.length === 0 && (
                <div style={{ textAlign: 'center', color: '#718096', marginTop: '40px' }}>
                  Ask me about policies, leave, IT setup, or any onboarding questions!
                </div>
              )}
              {chatMessages.map((msg, idx) => (
                <div key={idx} className={`chat-message ${msg.type}`}>
                  <div className="message-bubble">{msg.text}</div>
                </div>
              ))}
              {chatLoading && (
                <div className="chat-message bot">
                  <div className="message-bubble">Thinking...</div>
                </div>
              )}
            </div>
            <div className="chat-input-container">
              <input
                type="text"
                className="chat-input"
                placeholder="Type your question..."
                value={chatInput}
                onChange={(e) => setChatInput(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && handleChatSend()}
              />
              <button 
                onClick={handleChatSend} 
                className="btn-send"
                disabled={chatLoading || !chatInput.trim()}
              >
                Send
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default EmployeeDashboard;
