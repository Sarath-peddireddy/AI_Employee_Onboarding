# 🔧 Document Upload Troubleshooting Guide

## ✅ What Was Fixed

I've updated your project to properly configure Tesseract OCR:

1. **Backend `main.py`** - Now reads `TESSERACT_PATH` from `.env` and configures pytesseract
2. **Backend `.env`** - Updated Tesseract path to Windows default: `C:\Program Files\Tesseract-OCR\tesseract.exe`
3. **Frontend** - Improved error messages for upload failures
4. **All frontend pages** - Now using environment variables for API URL

---

## 🚀 Step-by-Step Fix

### Step 1: Verify Tesseract Installation

**Check if Tesseract is installed:**

```powershell
# Windows PowerShell
tesseract --version

# Expected output:
# tesseract 5.x.x
```

If this fails, **install Tesseract**:
1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer
3. **Check "Add Tesseract to PATH"** during installation
4. Restart your terminal and verify with `tesseract --version`

---

### Step 2: Update Your .env File

Your `.env` file has been updated, but verify it has the correct path:

```env
# backend/.env
TESSERACT_PATH=C:\Program Files\Tesseract-OCR\tesseract.exe
```

**If Tesseract is installed in a different location:**
1. Find it: `C:\Program Files\Tesseract-OCR\tesseract.exe` (or search your C: drive)
2. Update `TESSERACT_PATH` in `backend/.env` with the correct path

---

### Step 3: Restart Backend

```bash
cd backend
# Kill the old process (Ctrl+C if running)
# Then restart:
python main.py
```

You should see in the console:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

---

### Step 4: Test Document Upload

1. Open http://localhost:3000
2. Login with: `newbie@company.com` / `password`
3. Scroll to the document upload section
4. Upload a PNG, JPG, or PDF file
5. You should see: ✅ **"Document uploaded successfully!"**

---

## 📋 Supported File Formats

- ✅ **Images**: PNG, JPG, JPEG
- ✅ **Documents**: PDF
- ❌ **Other formats**: DOCX, TXT, XLSX (not supported)

---

## 🐛 If Upload Still Fails

### Error: "Tesseract is not installed on this system"

**Solution:**
```bash
# Check if Tesseract is in PATH
where tesseract

# If empty, Tesseract isn't in PATH
# 1. Reinstall Tesseract with "Add to PATH" option
# 2. OR manually add path: Edit environment variables > Add to PATH
```

### Error: "File format not supported"

**Solution:**
- Only PDF, PNG, JPG files are supported
- Convert other formats to PDF first

### Error: "OCR failed: Permission denied"

**Solution:**
```bash
# Restart the backend to reset file handles
# Stop backend (Ctrl+C)
# Start again: python main.py
```

### Backend Console Shows No Error But Upload Fails

**Debug: Check backend logs**
```bash
# Backend will show errors like:
# "FileNotFoundError: tesseract is not installed"
# "CalledProcessError: tesseract"

# Check the exact error message and fix accordingly
```

---

## 🔍 How Document Upload Works Now

```
Frontend (Upload File)
        ↓
HTTP POST to /api/documents/upload
        ↓
Backend receives file
        ↓
Tesseract OCR processes file
        ↓
Extract text from image/PDF
        ↓
Save to SQLite database
        ↓
Return extracted text to frontend
        ↓
Display success message
```

---

## 💾 Database Check

If you want to verify documents are saving:

```bash
# In a terminal at backend directory
sqlite3 onboarding.db

# Inside sqlite3:
> SELECT * FROM documents;
> .quit
```

---

## 🆘 Complete Reset (If Still Having Issues)

```bash
# 1. Stop all terminals (Ctrl+C)

# 2. Delete old database
cd backend
rm onboarding.db

# 3. Delete frontend cache
cd ../frontend
rm -r node_modules
npm install

# 4. Restart backend
cd ../backend
python main.py

# 5. Restart frontend (new terminal)
cd frontend
npm start

# 6. Test upload again
```

---

## ✨ What Changed In Code

### backend/main.py
```python
# NEW - Added Tesseract configuration
tesseract_path = os.getenv("TESSERACT_PATH")
if tesseract_path:
    pytesseract.pytesseract.pytesseract_cmd = tesseract_path
```

### backend/.env
```env
# UPDATED - Now points to Windows installation
TESSERACT_PATH=C:\Program Files\Tesseract-OCR\tesseract.exe
```

### frontend pages (EmployeeDashboard.js, HRDashboard.js)
```javascript
// UPDATED - Now uses environment variable
const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// IMPROVED ERROR MESSAGES
alert(`❌ Upload failed: ${errorMsg}...`);
```

---

## 📞 Quick Help

| Issue | Solution |
|-------|----------|
| "tesseract is not installed" | Install from https://github.com/UB-Mannheim/tesseract/wiki |
| "File format not supported" | Use PNG, JPG, or PDF only |
| Upload button doesn't work | Ensure backend is running on port 8000 |
| Network error | Check REACT_APP_API_URL in frontend/.env |
| Upload succeeds but no text extracted | File might be image-only without text; Tesseract can't extract from pure images well |

---

## ✅ Final Checklist

- [ ] Tesseract installed and in PATH
- [ ] `tesseract --version` works in terminal
- [ ] `TESSERACT_PATH` in `backend/.env` is correct
- [ ] Backend restarted after code changes
- [ ] Frontend restarted
- [ ] Login and navigate to upload section
- [ ] Upload a PDF or image file
- [ ] See "Document uploaded successfully!" message

---

**Need more help? Check the error message in the backend console or browser DevTools (F12)**
