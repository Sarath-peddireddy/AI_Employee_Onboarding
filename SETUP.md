# AI-Native Employee Onboarding Platform

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8+ installed
- Node.js 16+ and npm installed
- Tesseract OCR installed (for document processing)

### Install Tesseract OCR

**Windows:**
```bash
# Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
# Run the installer and add to PATH
```

**Mac:**
```bash
brew install tesseract
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

---

## 📦 Installation Steps

### 1. Backend Setup

```bash
# Navigate to backend folder
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Run the backend server
python main.py
```

The backend will start on **http://localhost:8000**

### 2. Frontend Setup

Open a **NEW terminal window** and:

```bash
# Navigate to frontend folder
cd frontend

# Install dependencies
npm install

# Start the React app
npm start
```

The frontend will open automatically at **http://localhost:3000**

---

## 🎯 Demo Accounts

Login with these credentials:

**Employee View:**
- Email: `newbie@company.com`
- Password: `password`

**Manager View:**
- Email: `manager@company.com`
- Password: `password`

**HR Admin View:**
- Email: `hr@company.com`
- Password: `password`

---

## ✨ Key Features Demonstrated

### Employee Experience:
1. **AI-Generated Personalized Tasks** - Smart task generation based on role/department
2. **Document Upload with OCR** - Upload documents and auto-extract data
3. **AI Chatbot Assistant** - Ask questions about policies, leave, IT setup
4. **Real-time Progress Tracking** - Visual progress dashboard
5. **Interactive Task Management** - Check off tasks as you complete them

### HR/Manager Dashboard:
1. **Employee Onboarding Overview** - See all employees and their status
2. **Analytics & Insights** - Completion rates, document uploads, metrics
3. **Real-time Monitoring** - Track onboarding progress across organization

---

## 🔧 Troubleshooting

**Backend won't start:**
- Make sure port 8000 is free
- Check Python version: `python --version` (needs 3.8+)
- Try: `pip install -r requirements.txt --upgrade`

**Frontend won't start:**
- Make sure port 3000 is free
- Delete `node_modules` and run `npm install` again
- Check Node version: `node --version` (needs 16+)

**OCR not working:**
- Verify Tesseract is installed: `tesseract --version`
- Make sure it's in your system PATH

**API errors:**
- Check backend is running at http://localhost:8000
- Open http://localhost:8000 in browser - should see API message

---

## 📁 Project Structure

```
ai-onboarding-platform/
├── backend/
│   ├── main.py              # FastAPI backend
│   ├── requirements.txt     # Python dependencies
│   └── onboarding.db        # SQLite database (auto-created)
├── frontend/
│   ├── src/
│   │   ├── App.js          # Main React app
│   │   ├── App.css         # Styling
│   │   ├── index.js        # Entry point
│   │   └── pages/
│   │       ├── Login.js            # Login page
│   │       ├── EmployeeDashboard.js # Employee view
│   │       └── HRDashboard.js       # HR/Manager view
│   ├── public/
│   └── package.json
└── docs/
    ├── SETUP.md
    ├── proposal.pdf         # Two-pager proposal
    └── architecture.png     # System architecture diagram
```

---

## 🎬 Demo Flow

1. **Login** as `newbie@company.com` / `password`
2. **View personalized onboarding tasks** (AI-generated based on role)
3. **Upload a document** (PDF/Image) - See OCR extraction
4. **Chat with AI assistant** - Ask "How do I apply for leave?"
5. **Mark tasks as complete** - Watch progress update
6. **Logout and login as HR** - `hr@company.com` / `password`
7. **View HR dashboard** - See employee status, metrics, analytics

---

## 🌟 AI-Native Capabilities

1. **Smart Task Generation** - DeepSeek AI generates personalized onboarding checklists
2. **Document Intelligence** - OCR extracts text from uploaded documents
3. **Conversational Assistant** - AI chatbot answers employee queries
4. **Context-Aware Responses** - AI knows user's role, department, joining date

---

## 📊 Tech Stack

**Backend:**
- FastAPI (Python web framework)
- SQLite (Database)
- DeepSeek API (AI/LLM)
- Pytesseract (OCR)
- PyPDF2 (PDF processing)

**Frontend:**
- React 18
- Axios (HTTP client)
- React Router (Navigation)

---

## 🔐 Security Notes

- Passwords are stored in plain text (THIS IS A PROTOTYPE - use bcrypt in production)
- API key is hardcoded (move to environment variables in production)
- No HTTPS (use SSL certificates in production)
- Basic authentication only (implement JWT tokens in production)

---

## 📞 Support

If you encounter any issues:
1. Check both terminals are running (backend + frontend)
2. Clear browser cache and refresh
3. Restart both servers
4. Check console logs for errors

---

**Built for AuthBridge Assessment**
AI-Native Employee Onboarding Platform Prototype
