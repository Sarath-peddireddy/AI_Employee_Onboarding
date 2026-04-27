# ⚡ Quick Start - 5 Minute Setup

## 📍 What I've Created For You

✅ **`.gitignore`** - Prevents committing sensitive files  
✅ **`backend/.env`** + **`backend/.env.example`** - Backend configuration  
✅ **`frontend/.env`** + **`frontend/.env.example`** - Frontend configuration  
✅ **`CONFIGURATION.md`** - Detailed guide on all config files  
✅ **`DEVELOPMENT.md`** - Complete development guide  
✅ **Updated backend code** - Now uses environment variables  

---

## 🚀 Run in 5 Minutes

### Step 1: Install System Dependencies
```bash
# Windows: Download and install Tesseract
# https://github.com/UB-Mannheim/tesseract/wiki

# macOS:
brew install tesseract

# Linux:
sudo apt-get install tesseract-ocr
```

### Step 2: Backend Setup
```bash
cd backend
pip install -r requirements.txt
python main.py
```
✅ Backend runs on: **http://localhost:8000**

### Step 3: Frontend Setup (NEW TERMINAL)
```bash
cd frontend
npm install
npm start
```
✅ Frontend opens: **http://localhost:3000**

### Step 4: Login
```
Email:    newbie@company.com
Password: password
```

---

## 🔐 Important: Add Your API Key

### Get DeepSeek API Key
1. Visit: https://platform.deepseek.com
2. Sign up (free)
3. Create API key
4. Copy the key

### Add to Backend
```bash
# Edit: backend/.env
DEEPSEEK_API_KEY=sk-your-key-here
```

---

## 📁 File Locations Reference

```
your-project/
├── .gitignore              ← Don't commit secrets
├── backend/
│   ├── .env               ← Your API keys (SECRET - not in Git)
│   ├── .env.example       ← Template for others
│   ├── main.py            ← Updated to use .env
│   └── requirements.txt
└── frontend/
    ├── .env               ← Your config (not in Git)
    ├── .env.example       ← Template for others
    └── src/
        └── pages/
            └── Login.js   ← Updated to use environment variables
```

---

## ✅ Checklist

- [ ] Installed Tesseract OCR
- [ ] Created DeepSeek account and got API key
- [ ] Ran backend setup (`pip install` + `python main.py`)
- [ ] Backend running on http://localhost:8000
- [ ] Ran frontend setup (`npm install` + `npm start`)
- [ ] Frontend running on http://localhost:3000
- [ ] Successfully logged in with test account
- [ ] Read `.gitignore` and understand what NOT to commit

---

## 📖 Documentation

| Document | Purpose |
|----------|---------|
| **CONFIGURATION.md** | Detailed explanation of all config files |
| **DEVELOPMENT.md** | Full development guide with troubleshooting |
| **SETUP.md** | Original quick-start guide |
| **README.md** | Project overview and features |

---

## 🆘 Quick Troubleshoot

| Issue | Solution |
|-------|----------|
| Backend won't start | Run: `pip install -r requirements.txt` |
| Frontend won't start | Run: `npm install` (delete node_modules if stuck) |
| "DEEPSEEK_API_KEY not found" | Add key to `backend/.env` |
| "Cannot connect to backend" | Ensure backend runs on port 8000 |
| "CORS error" | Check `CORS_ORIGINS` in `backend/.env` |

---

## 🎓 Next Steps

1. **Explore the codebase**
   - Backend: `backend/main.py`
   - Frontend: `frontend/src/App.js`

2. **Read the documentation**
   - See [DEVELOPMENT.md](DEVELOPMENT.md) for full guide
   - See [CONFIGURATION.md](CONFIGURATION.md) for detailed config info

3. **Make a commit**
   ```bash
   git add .gitignore backend/.env.example frontend/.env.example
   git commit -m "Add configuration templates and .gitignore"
   ```

4. **Never commit**
   ```bash
   # Don't commit these:
   backend/.env
   frontend/.env
   *.db
   node_modules/
   ```

---

## 💡 Pro Tips

✨ **Backend hot-reload:** Changes to `main.py` auto-refresh the server  
✨ **Frontend hot-reload:** Changes to `src/*.js` auto-refresh the page  
✨ **Check API docs:** Visit http://localhost:8000/docs when backend runs  
✨ **Database reset:** Delete `onboarding.db` to start fresh (demo data recreates)

---

**Ready? Happy coding! 🎉**

Questions? Check [DEVELOPMENT.md](DEVELOPMENT.md) or [CONFIGURATION.md](CONFIGURATION.md)
