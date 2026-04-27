# ⚙️ Configuration Files Guide

## 📍 File Locations

Your project now has the following configuration structure:

```
ai-employee-onboarding/
│
├── .gitignore                          ✅ Created - Root level
├── .env (NOT committed to Git)        
│   ├── backend/.env                   ✅ Created - Backend config
│   └── frontend/.env                  ✅ Created - Frontend config
│
├── .env.example files (FOR REFERENCE)
│   ├── backend/.env.example           ✅ Created - Backend template
│   └── frontend/.env.example          ✅ Created - Frontend template
│
├── DEVELOPMENT.md                     ✅ Created - Full setup guide
├── README.md                          ✅ Existing - Project overview
└── SETUP.md                           ✅ Existing - Quick start
```

---

## 📝 What Each File Does

### 1. **`.gitignore`** (Root Level)
- **Location:** `d:\SarathProject\.gitignore`
- **Purpose:** Tells Git which files NOT to commit to version control
- **What it ignores:**
  - `.env` files (keeps API keys private)
  - `node_modules/` (npm dependencies)
  - `__pycache__/` (Python cache)
  - `*.db` (local database)
  - `uploads/` (user-uploaded files)
  - IDE folders (`.vscode/`, `.idea/`)
  - OS files (`.DS_Store`, `Thumbs.db`)

#### ✅ This file is COMMITTED to Git
```bash
git add .gitignore
git commit -m "Add .gitignore"
```

---

### 2. **Backend `.env`** (DO NOT COMMIT)
- **Location:** `d:\SarathProject\backend\.env`
- **Example:** `d:\SarathProject\backend\.env.example`
- **What to configure:**
  - DeepSeek API Key (your LLM credentials)
  - Database path
  - Server host/port
  - Tesseract OCR path
  - CORS settings

#### ❌ This file is IGNORED by Git
```bash
# Don't commit:
git add backend/.env  # ❌ WRONG

# Instead, use the example:
git add backend/.env.example  # ✅ RIGHT
```

#### How to Setup
```bash
cd backend
cp .env.example .env
# Edit .env and fill in your values:
# - Add your DEEPSEEK_API_KEY
# - Set TESSERACT_PATH for your OS
```

---

### 3. **Frontend `.env`** (DO NOT COMMIT)
- **Location:** `d:\SarathProject\frontend\.env`
- **Example:** `d:\SarathProject\frontend\.env.example`
- **What to configure:**
  - Backend API URL
  - Feature flags
  - Debug mode

#### ❌ This file is IGNORED by Git
```bash
cd frontend
cp .env.example .env
# Edit .env and fill in your values:
# - REACT_APP_API_URL=http://localhost:8000
```

---

### 4. **Backend `.env.example`** (COMMIT to Git)
- **Location:** `d:\SarathProject\backend\.env.example`
- **Purpose:** Template showing what variables are needed
- **Benefits:**
  - Developers see what keys are needed
  - Security (API keys not exposed)
  - Easy onboarding for team members

```bash
git add backend/.env.example
git commit -m "Add backend .env.example template"
```

---

### 5. **Frontend `.env.example`** (COMMIT to Git)
- **Location:** `d:\SarathProject\frontend\.env.example`
- **Purpose:** Template showing what configuration is needed

```bash
git add frontend/.env.example
git commit -m "Add frontend .env.example template"
```

---

## 🔐 Security Best Practices

### ✅ DO THIS
```bash
# Keep API keys in .env (not committed)
DEEPSEEK_API_KEY=sk-your-secret-key
```

### ❌ DON'T DO THIS
```bash
# Never hardcode keys in code
const API_KEY = "sk-555d7c0607fc46bf8a54dbe84e3d1e14";  // ❌ WRONG

# Never commit .env file
git add backend/.env  # ❌ WRONG
```

---

## 🚀 Quick Setup Checklist

### Step 1: Clone/Setup Project
```bash
# If cloning from Git:
git clone <repository-url>
cd ai-employee-onboarding
```

### Step 2: Backend Setup
```bash
cd backend

# Copy example to actual .env
cp .env.example .env

# Edit .env file
# Change these values:
# - DEEPSEEK_API_KEY (get from https://platform.deepseek.com)
# - TESSERACT_PATH (based on your OS)

# Install dependencies
pip install -r requirements.txt

# Run server
python main.py
```

### Step 3: Frontend Setup
```bash
# In a NEW terminal
cd frontend

# Copy example to actual .env
cp .env.example .env

# Edit .env if needed (usually defaults work)

# Install dependencies
npm install

# Run frontend
npm start
```

### Step 4: Test the Application
```
Open: http://localhost:3000
Login with: newbie@company.com / password
```

---

## 📋 Environment Variables Explained

### Backend Configuration (backend/.env)

| Variable | Value | Description |
|----------|-------|-------------|
| `DEEPSEEK_API_KEY` | `sk-xxxxx` | **REQUIRED** - Get from https://platform.deepseek.com |
| `DEEPSEEK_API_BASE` | `https://api.deepseek.com` | API endpoint (usually fixed) |
| `SERVER_PORT` | `8000` | Port for FastAPI server |
| `DATABASE_PATH` | `onboarding.db` | SQLite database file name |
| `TESSERACT_PATH` | `/usr/bin/tesseract` | Path to OCR binary |
| `CORS_ORIGINS` | `http://localhost:3000` | Frontend URL (for local dev) |

### Frontend Configuration (frontend/.env)

| Variable | Value | Description |
|----------|-------|-------------|
| `REACT_APP_API_URL` | `http://localhost:8000` | Backend server URL |
| `REACT_APP_ENV` | `development` | Environment mode |
| `REACT_APP_ENABLE_OCR` | `true` | Enable file upload with OCR |
| `REACT_APP_DEBUG` | `false` | Enable debug logs |

---

## 🔄 Team Collaboration

### For New Team Members

```bash
# 1. Clone repository
git clone <url>

# 2. Create .env from example
cd backend
cp .env.example .env

cd ../frontend
cp .env.example .env

# 3. Ask lead dev for .env values
# They provide: API keys, credentials, URLs

# 4. Paste values into .env files

# 5. Install and run
pip install -r requirements.txt  # backend
npm install                       # frontend
```

### For Deployment

```bash
# Production .env (never commit!)
ENVIRONMENT=production
DEEPSEEK_API_KEY=sk-prod-key
CORS_ORIGINS=https://yourdomain.com
```

---

## ✅ Git Workflow with .env Files

### Initial Setup
```bash
# 1. Create .example files (commit these)
git add backend/.env.example
git add frontend/.env.example
git commit -m "Add .env templates"

# 2. Create actual .env files (DON'T commit)
echo "backend/.env" >> .gitignore
echo "frontend/.env" >> .gitignore
git add .gitignore
git commit -m "Add .env to .gitignore"

# 3. Create actual .env files from examples
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# 4. Edit .env files with your values (secret!)
# DO NOT COMMIT THESE
```

### Everyday Workflow
```bash
# Make changes (except .env)
git add .
git commit -m "Your changes"
git push

# Colleagues pull your changes
# Their .env stays untouched (not synced)
# They use their own API keys, local paths, etc.
```

---

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'dotenv'"
```bash
pip install python-dotenv
```

### ".env file not found" warning (safe to ignore)
```bash
# This happens before first run
# Just create the file:
cd backend
cp .env.example .env
```

### Environment variables not loading
```bash
# Make sure file is named exactly: .env (not .env.local)
# On Windows, ensure file type is "All Files" when creating

# Restart the application
python main.py  # or npm start
```

---

## 📚 Reference Files

- [DEVELOPMENT.md](DEVELOPMENT.md) - Complete setup guide
- [SETUP.md](SETUP.md) - Quick start
- [README.md](README.md) - Project overview
- `.env.example` files - Configuration templates

---

**Last Updated:** April 2026  
**Version:** 1.0.0
