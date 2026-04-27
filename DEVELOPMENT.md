# 🚀 Development Setup Guide

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Environment Configuration](#environment-configuration)
3. [Project Structure](#project-structure)
4. [Running the Project](#running-the-project)
5. [API Documentation](#api-documentation)
6. [Troubleshooting](#troubleshooting)

---

## 📋 Prerequisites

Before starting, ensure you have:

### Required Software
- **Python 3.8+** - Download from [python.org](https://www.python.org/downloads/)
- **Node.js 16+** - Download from [nodejs.org](https://nodejs.org/)
- **Git** - Download from [git-scm.com](https://git-scm.com/)

### System Dependencies

#### Windows
```bash
# Download Tesseract OCR installer from:
# https://github.com/UB-Mannheim/tesseract/wiki
# 
# Steps:
# 1. Download the latest .exe installer
# 2. Run the installer
# 3. When prompted, check "Add Tesseract to PATH"
# 4. Complete installation
# 5. Verify installation:
tesseract --version
```

#### macOS
```bash
brew install tesseract
# Verify:
tesseract --version
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
# Verify:
tesseract --version
```

---

## 🔧 Environment Configuration

### Backend Configuration (.env)

The `.env` file should be located in the `backend/` directory:

```
backend/
├── .env
├── main.py
├── requirements.txt
└── onboarding.db (auto-created)
```

**Required Variables:**
```env
# DeepSeek API Key (Get from https://platform.deepseek.com)
DEEPSEEK_API_KEY=sk-your-api-key-here

# Server Configuration
SERVER_HOST=localhost
SERVER_PORT=8000

# Database
DATABASE_PATH=onboarding.db

# Frontend CORS
CORS_ORIGINS=http://localhost:3000

# Tesseract OCR Path
TESSERACT_PATH=/usr/bin/tesseract  # macOS/Linux
# For Windows, if added to PATH, you can leave this empty
```

### Frontend Configuration (.env)

The `.env` file should be located in the `frontend/` directory:

```
frontend/
├── .env
├── package.json
├── public/
└── src/
```

**Required Variables:**
```env
# Backend API URL
REACT_APP_API_URL=http://localhost:8000

# Optional Features
REACT_APP_ENABLE_OCR=true
REACT_APP_ENABLE_AI_CHAT=true
REACT_APP_DEBUG=false
```

---

## 📁 Project Structure

```
ai-employee-onboarding/
│
├── backend/
│   ├── .env                    # Backend environment variables
│   ├── main.py                 # FastAPI application
│   ├── requirements.txt        # Python dependencies
│   └── onboarding.db          # SQLite database (auto-created)
│
├── frontend/
│   ├── .env                    # Frontend environment variables
│   ├── package.json            # npm configuration
│   ├── public/
│   │   └── index.html          # HTML template
│   └── src/
│       ├── App.js              # Main React component
│       ├── App.css             # Application styles
│       ├── index.js            # React entry point
│       └── pages/
│           ├── Login.js        # Login page
│           ├── EmployeeDashboard.js
│           └── HRDashboard.js
│
├── .gitignore                  # Git ignore file
├── README.md                   # Project overview
├── SETUP.md                    # Quick start guide
├── DEVELOPMENT.md              # This file
└── docs/
    └── DEMO_SCRIPT.md          # Demo walkthrough
```

---

## 🎯 Running the Project

### Option 1: Sequential Terminal (Recommended for Beginners)

#### Terminal 1 - Backend
```bash
cd backend
pip install -r requirements.txt
python main.py
```
Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

#### Terminal 2 - Frontend
```bash
cd frontend
npm install
npm start
```
Expected output:
```
Compiled successfully!
You can now view ai-onboarding-frontend in the browser.
```

### Option 2: Concurrent Execution (Advanced)

**Windows (PowerShell):**
```powershell
# Terminal 1
cd backend; pip install -r requirements.txt; python main.py

# Terminal 2 (new window)
cd frontend; npm install; npm start
```

**macOS/Linux (Bash):**
```bash
# Terminal 1
cd backend && pip install -r requirements.txt && python main.py &

# Terminal 2
cd frontend && npm install && npm start
```

---

## 🔐 Demo Accounts

Login with these credentials to test different roles:

| Role | Email | Password |
|------|-------|----------|
| 👤 **Employee** | newbie@company.com | password |
| 👔 **Manager** | manager@company.com | password |
| 👨‍💼 **HR Admin** | hr@company.com | password |

---

## 📡 API Documentation

### Base URL
```
http://localhost:8000
```

### Key Endpoints

#### Authentication
```
POST /api/login
Content-Type: application/json

{
  "email": "newbie@company.com",
  "password": "password"
}
```

#### Get User Info
```
GET /api/users/{user_id}
```

#### Get Onboarding Tasks
```
GET /api/tasks/{user_id}
```

#### Upload Document with OCR
```
POST /api/upload
Content-Type: multipart/form-data

- user_id: integer
- doc_type: string (e.g., "resume", "id_proof", "contract")
- file: binary (PDF, PNG, JPG)
```

#### AI Chat
```
POST /api/chat
Content-Type: application/json

{
  "user_id": integer,
  "message": "How do I submit my tax documents?"
}
```

---

## 🐛 Troubleshooting

### Backend Issues

#### 1. ModuleNotFoundError: No module named 'xxx'
```bash
cd backend
pip install -r requirements.txt
```

#### 2. Address already in use (Port 8000)
```bash
# Kill existing process on port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -i :8000
kill -9 <PID>
```

#### 3. Tesseract not found error
```bash
# Windows - Ensure it's installed and in PATH
# macOS:
brew install tesseract

# Linux:
sudo apt-get install tesseract-ocr
```

#### 4. DeepSeek API Error (401 Unauthorized)
- Verify your API key in `.env`
- Get a new key from: https://platform.deepseek.com
- Check that DEEPSEEK_API_KEY is set correctly

### Frontend Issues

#### 1. npm ERR! code ERESOLVE
```bash
cd frontend
npm install --legacy-peer-deps
npm start
```

#### 2. Port 3000 already in use
```bash
# Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -i :3000
kill -9 <PID>
```

#### 3. Cannot connect to backend (CORS error)
- Verify backend is running on http://localhost:8000
- Check REACT_APP_API_URL in `.env`
- Ensure CORS_ORIGINS in backend `.env` includes frontend URL

#### 4. Blank page or loading forever
```bash
# Clear Node modules and reinstall
cd frontend
rm -rf node_modules
npm install
npm start
```

### Database Issues

#### 1. Database corrupted
```bash
# Delete and recreate (data will be reset)
cd backend
rm onboarding.db
python main.py
```

#### 2. Check database contents
```bash
# Using sqlite3 CLI
sqlite3 onboarding.db
> SELECT * FROM users;
> SELECT * FROM tasks;
> .quit
```

---

## 🔄 Workflow

### During Development

1. **Keep terminals open** for backend and frontend
2. **Hot reload enabled** - Changes auto-refresh
3. **Check console** for errors and logs

### Making Changes

```bash
# Backend changes
# Edit main.py → Save → Server auto-reloads

# Frontend changes
# Edit src/*.js → Save → Page auto-refreshes
```

---

## 📦 Dependencies Overview

### Backend (main.py)
| Package | Purpose |
|---------|---------|
| FastAPI | Web framework |
| Uvicorn | ASGI server |
| SQLAlchemy | ORM (optional, SQLite3 used directly) |
| OpenAI | LLM API (DeepSeek compatible) |
| Pytesseract | OCR document processing |
| Pillow | Image handling |
| PyPDF2 | PDF text extraction |
| python-dotenv | Environment variable loading |

### Frontend (package.json)
| Package | Purpose |
|---------|---------|
| React | UI library |
| react-router-dom | Client-side routing |
| Axios | HTTP client |
| lucide-react | UI icons |

---

## 🚢 Production Deployment

Before deploying to production:

1. **Security Hardening**
   ```env
   ENVIRONMENT=production
   SECRET_KEY=<generate-strong-key>
   CORS_ORIGINS=https://yourdomain.com
   ```

2. **Database Migration**
   - Use proper PostgreSQL or MySQL
   - Execute migrations

3. **API Key Management**
   - Use AWS Secrets Manager or HashiCorp Vault
   - Never store keys in code

4. **Frontend Build**
   ```bash
   cd frontend
   npm run build
   # Deploy build/ folder to hosting
   ```

5. **Backend Deployment**
   - Use Gunicorn + Nginx
   - Enable HTTPS
   - Set up monitoring

---

## 📞 Support

- **API Issues**: Check `http://localhost:8000/docs` (Swagger UI)
- **Frontend Issues**: Check browser DevTools (F12)
- **Database Issues**: Use SQLite Studio or CLI
- **OCR Issues**: Verify Tesseract installation

---

**Last Updated:** April 2026
**Version:** 1.0.0
