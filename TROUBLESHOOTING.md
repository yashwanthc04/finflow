# 🔧 Failed to Fetch - Troubleshooting Guide

## Problem: "Error: Failed to fetch" or "Backend Offline"

This error means the frontend **cannot communicate with the backend server**.

---

## ✅ Quick Fix (Try These First)

### Step 1: Check Something is Actually Running

Open a terminal and check if Flask is running:

**Windows:**
```powershell
netstat -ano | findstr 5000
```

**Mac/Linux:**
```bash
lsof -i :5000
```

**Result:**
- ✅ If shows Python process → Backend is running, go to Step 2
- ❌ If no results → Backend isn't running, go to Step 3

### Step 2: Backend is Running But Still Failing

**Most Common:** Wrong backend version running

You have TWO possible backends:

**Option A: New Unified Backend** (Recommended)
```bash
python backend/app.py
```
- Uses `/upload` endpoint
- Serves frontend from root

**Option B: Old Legacy Backend**
```bash
python bankstatement/api_server.py
```
- Uses `/api/process` endpoint
- Standalone API only

**Fix:** 
1. Kill ALL Python processes on port 5000
2. Start ONLY the new backend: `python backend/app.py`
3. Open http://127.0.0.1:5000

### Step 3: Backend Isn't Running

**Windows:**
```bash
cd bank
python backend/app.py
```

**Mac/Linux:**
```bash
cd bank
python3 backend/app.py
```

**Expected Output:**
```
- Running on http://127.0.0.1:5000
- Debug mode: on
```

If you see errors, continue below.

---

## 🔍 Detailed Diagnosis

### Issue 1: Port 5000 Already in Use

**Error:** `Address already in use`

**Fix:**

**Windows:**
```powershell
netstat -ano | findstr 5000
taskkill /PID <PID> /F
```

**Mac/Linux:**
```bash
lsof -i :5000
kill -9 <PID>
```

Or change port in `backend/app.py`:
```python
app.run(debug=True, host="127.0.0.1", port=5001)  # Change 5000 to 5001
```

### Issue 2: ModuleNotFoundError

**Error:** `ModuleNotFoundError: No module named 'flask'`

**Fix:**
```bash
pip install -r requirements.txt
```

Or individually:
```bash
pip install flask flask-cors pandas pytesseract pdf2image PyMuPDF
```

### Issue 3: Tesseract Missing

**Error:** `tesseract is not installed or it's not in your PATH`

**Fix:** Install Tesseract OCR

**Windows:**
1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run installer
3. Install to: `C:\Program Files\Tesseract-OCR` (default)
4. Restart Python/Flask

**Mac:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

### Issue 4: Virtual Environment Not Activated

**Fix:**

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

Check activation: Should see `(venv)` at start of terminal.

---

## 🚀 Step-by-Step Recovery

Follow these in order:

### 1. Kill All Python Processes
```bash
# Windows
taskkill /F /IM python.exe

# Mac/Linux
pkill -f python
```

### 2. Check Backend File Exists
```bash
ls backend/app.py       # Mac/Linux
dir backend/app.py      # Windows
```

Should exist. If not, something went wrong with setup.

### 3. Create Fresh Virtual Environment
```bash
# Deactivate current if any
deactivate

# Delete old
rm -rf venv         # Mac/Linux
rmdir /s venv       # Windows

# Create new
python -m venv venv

# Activate
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux
```

### 4. Install Clean Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Start Backend
```bash
python backend/app.py
```

Wait for output showing port 5000 is running.

### 6. Test Endpoint

Open new terminal (keep Flask running):

**Windows:**
```powershell
Invoke-WebRequest http://127.0.0.1:5000/api/health
```

**Mac/Linux:**
```bash
curl http://127.0.0.1:5000/api/health
```

**Expected:**
```json
{"status":"online",...}
```

### 7. Open Browser
```
http://127.0.0.1:5000
```

Check status badge - should show green "Backend Online"

---

## 📋 Verification Checklist

- [ ] Flask server running on port 5000 (check terminal)
- [ ] Browser shows page title "FinFlow"
- [ ] Status badge shows green "Backend Online"
- [ ] Upload button is clickable
- [ ] Can select file
- [ ] "Analyze" button becomes enabled after file select

---

## 🐛 Still Having Issues?

### Check Browser Console
Press `F12` → Console tab
Look for error messages like:
- `Failed to fetch` → Backend not running
- `405 Method Not Allowed` → Wrong endpoint
- `CORS error` → Endpoint mismatch
- `404 Not Found` → Wrong path

### Check Django Logs
Look at the terminal where Flask is running.
Copy any error messages.

### Check Network Tab
Press `F12` → Network tab → Click Analyze button

See what URL it's calling and what response it gets.

---

## 🎯 Common Solutions Summary

| Symptom | Fix |
|---------|-----|
| "Backend Offline" badge | Start: `python backend/app.py` |
| 504 Gateway Timeout | Backend crashed, restart it |
| 404 Not Found | Wrong endpoint, check Endpoint Mismatch |
| CORS error | Ensure Flask-CORS is installed and enabled |
| Port 5000 in use | Kill process or use different port |
| "No module flask" | Run: `pip install -r requirements.txt` |
| Tesseract error | Install from github.com/UB-Mannheim/tesseract |
| File upload stuck | Backend is processing, wait or check logs |

---

## 🎯 Server Selection Guide

**Which backend should I run?**

- ✅ **Use NEW backend:** `python backend/app.py`
  - Serves frontend automatically
  - Modern REST API
  - All-in-one solution
  - Recommended!

- ❌ **Don't use old backend:** `python bankstatement/api_server.py`
  - Requires separate frontend serving
  - Legacy endpoint routing
  - Only use if you know why

---

## 📞 Still Stuck?

1. Check **README.md** troubleshooting section
2. Check **SETUP.md** for installation details
3. Try fresh virtual environment (cleanest solution)
4. Copy exact error message from terminal

---

## 🔗 Quick Commands Reference

```bash
# Start backend (BEST)
python backend/app.py

# Or with explicit Python
python -m flask --app backend/app.py run --port 5000

# Check if running
netstat -ano | findstr 5000          # Windows
lsof -i :5000                        # Mac/Linux

# Kill stuck process
taskkill /F /IM python.exe           # Windows
pkill -f python                      # Mac/Linux

# Test endpoint
curl http://127.0.0.1:5000/api/health  # Any OS

# Open in browser
http://127.0.0.1:5000
```

---

**Still not working? Enable Flask debug mode for detailed errors:**

In `backend/app.py`, last line shows:
```python
app.run(debug=True, host="127.0.0.1", port=5000)
```

The `debug=True` already shows detailed errors. Check terminal for full error messages.

Good luck! 🚀
