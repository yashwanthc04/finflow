# ⚡ Quick Start Guide - FinFlow 2.0

## 🆕 What's New?

**Authentication System Added!** 🔐
- Create user accounts with login/signup
- Secure dashboard access
- Token-based API protection

---

## 🚀 Start the App (3 Steps)

### Step 1: Start Backend

**Windows:**
```bash
cd c:\Users\HP\Downloads\bank
python backend/app.py
```

**Mac/Linux:**
```bash
cd ~/Downloads/bank
python3 backend/app.py
```

✅ You should see: `Running on http://127.0.0.1:5000`

### Step 2: Open Browser

Navigate to: **http://127.0.0.1:5000**

### Step 3: Create Account or Login

**First time?** Click "Sign up"
- Username: `testuser`
- Email: `test@example.com`
- Password: `test123456`
- Confirm password

↓ Automatically logged in and redirected to dashboard ↓

---

## 📋 First Time Setup

```bash
# 1. Install Tesseract OCR
# Windows: https://github.com/UB-Mannheim/tesseract/wiki
# Mac: brew install tesseract
# Linux: sudo apt-get install tesseract-ocr

# 2. Create environment
python -m venv venv
source venv/bin/activate  # Mac/Linux
# or
venv\Scripts\activate  # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run backend
python backend/app.py
```

---

## 📂 Project Structure

```
backend/app.py         ← Flask server (with auth)
frontend/
  ├── auth.html        ← Login/Signup page ⭐ NEW
  ├── index.html       ← Dashboard (protected)
  ├── style.css
  └── script.js
bankstatement/utils/   ← Processing modules
uploads/               ← Uploaded files
users.json             ← User database ⭐ NEW
```
bankstatement/utils/   ← Processing logic
uploads/               ← Stored files
requirements.txt       ← Dependencies
README.md              ← Full docs
SETUP.md               ← Step-by-step guide
```

---

## 🔌 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Dashboard |
| `/upload` | POST | Process statement |
| `/api/health` | GET | Status check |

---

## 📊 Workflow

```
Upload → OCR → Parse → Categorize → Summarize → Visualize
```

---

## ✅ Features

- 📂 Upload PDF, PNG, JPG
- 🔍 Automatic OCR extraction
- 📊 Interactive charts & tables
- 💰 Income/expense breakdown
- 🏷️ Auto categorization
- ⬇️ CSV export
- 🔄 Real-time processing

---

## 🛠️ Troubleshooting

**Backend offline?**
- Run: `python backend/app.py`
- Check: Port 5000 not in use

**"Tesseract not found"?**
- Install: https://github.com/UB-Mannheim/tesseract/wiki
- Windows: Use default path `C:\Program Files\Tesseract-OCR`

**"No transactions found"?**
- Ensure valid bank statement file
- Try high-quality scanned PDF (300+ DPI)
- Check file isn't corrupted

**Dependencies error?**
- Run: `pip install -r requirements.txt`
- Ensure venv is activated

---

## 🎨 Categories

Auto-detected categories:
- Food & Dining
- Shopping
- Transport
- Utilities
- Travel
- Entertainment
- Health
- Groceries
- Others

---

## 💡 Tips

1. **Large files** (20MB+) may take 1-2 minutes
2. **Best results**: 300+ DPI scanned PDFs
3. **Search**: Use search box to filter transactions
4. **Export**: Download CSV with one click
5. **Status**: Green dot = Backend online

---

## 📝 Environment Variables (.env)

```env
GROQ_API_KEY=your_key_here  # Optional: for AI features
```

---

## 🔗 Useful Links

- 📖 README.md - Full documentation
- 🔧 SETUP.md - Detailed setup guide
- 📊 REFACTORING_SUMMARY.md - Architecture overview
- 🔗 API response in README.md

---

## ⏱️ Performance

- **Processing time**: 5-30 seconds per file
- **File size limit**: 50MB
- **Recommended DPI**: 300+ for OCR
- **Browser**: Chrome/Firefox recommended

---

## 📞 Quick Help

| Problem | Solution |
|---------|----------|
| App won't start | `pip install flask flask-cors` |
| Port 5000 taken | Kill process or use port 5001 |
| OCR fails | Install Tesseract OCR |
| No file upload | Check file format (PDF/PNG/JPG) |
| Charts empty | Use valid bank statement |

---

## 🎯 Default Settings

- **Host**: 127.0.0.1 (localhost)
- **Port**: 5000
- **Debug**: ON (development)
- **Max file size**: 50MB
- **Allowed formats**: PDF, PNG, JPG, JPEG

---

## 🚀 Deploy to Production

(Future: See DEPLOY.md)

---

**Ready to analyze your finances? Let's go! 💎**

For detailed docs, see README.md or SETUP.md
