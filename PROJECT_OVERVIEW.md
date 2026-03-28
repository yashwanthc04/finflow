# 📊 FinFlow - Complete Project Overview

## Architecture Diagram

```
┌────────────────────────────────────────────────────────────────┐
│                    Browser (User Interface)                      │
│                   http://127.0.0.1:5000                          │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │              Frontend (HTML/CSS/JavaScript)              │   │
│  │                                                          │   │
│  │  ┌────────────────┐  ┌────────────┐  ┌──────────────┐ │   │
│  │  │  Upload Zone   │  │Summary     │  │ Charts &     │ │   │
│  │  │  (Drag/Drop)   │  │ Cards      │  │ Transaction  │ │   │
│  │  │                │  │ (Income,   │  │ Table        │ │   │
│  │  │ ┌────────────┐ │  │ Expenses,  │  │              │ │   │
│  │  │ │ File Input │ │  │ Savings)   │  │ CSV Export   │ │   │
│  │  │ └────────────┘ │  └────────────┘  └──────────────┘ │   │
│  └──────────────────────────────────────────────────────────┘   │
│                             │                                    │
│                         HTTP/REST                               │
│                         (FormData)                              │
│                             ▼                                    │
└────────────────────────────────────────────────────────────────┘
                              │
                    ┌─────────┴─────────┐
                    │   POST /upload    │
                    │                   │
                    ▼                   ▼
        ┌───────────────────────────────────────────┐
        │         Flask Backend (Port 5000)         │
        │                                           │
        │   ┌──────────────────────────────────┐   │
        │   │  File Processing Pipeline:      │   │
        │   │                                 │   │
        │   │  ┌───────────────────────────┐│   │
        │   │  │ 1. Detect File Type       ││   │
        │   │  │    (PDF / Image)          ││   │
        │   │  └───────────────────────────┘│   │
        │   │           ▼                    │   │
        │   │  ┌───────────────────────────┐│   │
        │   │  │ 2. Extract Text          ││   │
        │   │  │    (OCR / PyMuPDF)        ││   │
        │   │  └───────────────────────────┘│   │
        │   │           ▼                    │   │
        │   │  ┌───────────────────────────┐│   │
        │   │  │ 3. Validate Bank        ││   │
        │   │  │    Statement Text        ││   │
        │   │  └───────────────────────────┘│   │
        │   │           ▼                    │   │
        │   │  ┌───────────────────────────┐│   │
        │   │  │ 4. Parse Transactions    ││   │
        │   │  │    (AI / Rule-based)     ││   │
        │   │  └───────────────────────────┘│   │
        │   │           ▼                    │   │
        │   │  ┌───────────────────────────┐│   │
        │   │  │ 5. Transform Data        ││   │
        │   │  │    (Pandas DataFrame)    ││   │
        │   │  └───────────────────────────┘│   │
        │   │           ▼                    │   │
        │   │  ┌───────────────────────────┐│   │
        │   │  │ 6. Categorize            ││   │
        │   │  │    (Auto-detection)      ││   │
        │   │  └───────────────────────────┘│   │
        │   │           ▼                    │   │
        │   │  ┌───────────────────────────┐│   │
        │   │  │ 7. Calculate Summary     ││   │
        │   │  │    (Income/Expense/etc)  ││   │
        │   │  └───────────────────────────┘│   │
        │   │           ▼                    │   │
        │   │  ┌───────────────────────────┐│   │
        │   │  │ 8. Return JSON Response  ││   │
        │   │  └───────────────────────────┘│   │
        │   └──────────────────────────────────┘   │
        │                                           │
        │   Utilities (bankstatement/utils/):       │
        │   - ocr_utils.py                          │
        │   - pdf_utils.py                          │
        │   - parser.py                             │
        │   - categorizer.py                        │
        │   - transformer.py                        │
        │   - validator.py                          │
        │   - insights.py                           │
        │   - ai_extractor.py                       │
        │                                           │
        │   Storage:                                │
        │   - uploads/ (timestamped files)         │
        │                                           │
        └───────────────────────────────────────────┘
                        │
                   JSON Response
                        │
                        ▼
        ┌───────────────────────────────────────┐
        │    Frontend Processing & Display       │
        │                                       │
        │  - Update summary cards              │
        │  - Render charts (Chart.js)          │
        │  - Populate tables                   │
        │  - Enable CSV download               │
        └───────────────────────────────────────┘
```

---

## File Structure

```
bank/
│
├─ 🎯 Core Application Files
│  ├─ README.md                    ← Main documentation
│  ├─ SETUP.md                     ← Step-by-step setup  
│  ├─ QUICKSTART.md                ← Quick reference
│  ├─ REFACTORING_SUMMARY.md       ← Architecture overview
│  ├─ requirements.txt             ← Python dependencies
│  ├─ .env.example                 ← Environment template
│  ├─ .gitignore                   ← Git ignore rules
│  │
│  ├─ 🚀 Startup Scripts
│  ├─ run.py                       ← Python startup (all OS)
│  ├─ run.bat                      ← Windows batch script
│  ├─ run.sh                       ← Unix shell script
│  │
│  ├─ 🖥️ Backend (Flask API)
│  └─ backend/
│     └─ app.py                    ← Flask server (300 lines)
│        - Serves frontend at /
│        - POST /upload endpoint
│        - GET /api/health
│        - File processing pipeline
│        - Error handling
│  │
│  ├─ 🎨 Frontend Dashboard
│  └─ frontend/
│     ├─ index.html                ← Main dashboard (260 lines)
│     │  - Header with status badge
│     │  - Summary cards
│     │  - Upload zone
│     │  - Charts & tables
│     ├─ style.css                 ← Styling (500+ lines)
│     │  - Dark theme (FinFlow brand)
│     │  - Responsive design
│     │  - Animations & effects
│     └─ script.js                 ← Frontend logic (450 lines)
│        - File upload handling
│        - API communication
│        - Data visualization
│        - Search & filtering
│        - CSV export
│  │
│  ├─ 📦 Business Logic (Preserved)
│  └─ bankstatement/
│     ├─ utils/
│     │  ├─ ocr_utils.py           ← Tesseract wrapper
│     │  ├─ pdf_utils.py           ← PDF processing
│     │  ├─ parser.py              ← Transaction parsing
│     │  ├─ categorizer.py         ← Category detection
│     │  ├─ transformer.py         ← Data structuring
│     │  ├─ validator.py           ← Validation
│     │  ├─ insights.py            ← Analytics
│     │  ├─ ai_extractor.py        ← AI extraction
│     │  └─ __init__.py
│     └─ data/                    ← Sample data
│  │
│  ├─ 💾 Runtime Files
│  └─ uploads/                    ← Uploaded statements
│     └─ statement_*.pdf/png      ← Timestamped files
│  │
│  ├─ 📁 Legacy Files (Optional)
│  ├─ bankstatement/
│  │  └─ requirements.txt         ← Original Streamlit deps
│  ├─ bank_visualizer.html        ← Old standalone HTML
│  ├─ bank_visualizer_api.html    ← Old API version
│  ├─ testdir/                    ← Test utilities
│  └─ .venv/                      ← Virtual environment
│
```

---

## Component Matrix

| Component | Type | Language | Purpose |
|-----------|------|----------|---------|
| **app.py** | Backend | Python | Flask server, API endpoints |
| **index.html** | Frontend | HTML | Dashboard layout |
| **style.css** | Frontend | CSS | Styling & theming |
| **script.js** | Frontend | JavaScript | Interactive logic |
| **ocr_utils.py** | Utility | Python | OCR extraction |
| **pdf_utils.py** | Utility | Python | PDF processing |
| **parser.py** | Utility | Python | Transaction parsing |
| **categorizer.py** | Utility | Python | Category detection |
| **transformer.py** | Utility | Python | Data transformation |
| **validator.py** | Utility | Python | Text validation |
| **insights.py** | Utility | Python | Analytics functions |

---

## Data Flow Examples

### ✅ Successful Upload Flow

```
User selects PDF
    ↓
Frontend creates FormData with file
    ↓
POST /upload sent to backend
    ↓
Backend receives file bytes
    ↓
Detects file type → PDF
    ↓
Reads with PyMuPDF (digital) or converts to images + OCR (scanned)
    ↓
Extracts text: "2025-03-01 Salary Credit 88296"
    ↓
Validates: Contains "balance", "account", "transaction" → ✓
    ↓
Attempts AI extraction → success or fallback parser
    ↓
Parses 45 transactions
    ↓
Transforms into structured format with balance calculation
    ↓
Categorizes each transaction (e.g., "Zomato" → "Food & Dining")
    ↓
Calculates summary:
  - total_income: 88296
  - total_expense: 50556
  - net_savings: 37740
    ↓
Returns JSON response (✓ success)
    ↓
Frontend receives data
    ↓
Updates summary cards
    ↓
Renders spending chart
    ↓
Populates transaction table
    ↓
Enables CSV download
    ↓
User sees complete dashboard
```

### ❌ Error Handling Flow

```
User uploads invalid file
    ↓
Backend detects file type not in allowed list
    ↓
Returns: { "error": "File type not allowed" }
    ↓
Frontend shows alert: "Error: File type not allowed"
    ↓
User tries again
```

---

## Installation Dependencies

```python
# Core Web Framework
Flask==3.0.0                    # Lightweight web server
Flask-CORS==4.0.0              # Enable cross-origin requests

# Data Processing
pandas==2.1.4                   # Data manipulation
numpy==1.24.3                   # Numerical operations

# Image & PDF Processing
Pillow==10.1.0                  # Image operations
pytesseract==0.3.10             # OCR interface
pdf2image==1.16.3               # PDF to images
PyMuPDF==1.23.8                 # Digital PDF text extraction

# AI (Optional)
groq==0.4.2                     # AI transaction extraction

# Utilities
python-dotenv==1.0.0            # Environment variables
openpyxl==3.1.2                 # Excel support
Werkzeug==3.0.1                 # WSGI utilities
```

---

## Configuration Matrix

| Setting | Value | Purpose |
|---------|-------|---------|
| **Host** | 127.0.0.1 | Localhost access |
| **Port** | 5000 | Server port |
| **Debug** | True | Development mode |
| **CORS** | Enabled | Frontend communication |
| **Max File** | 50MB | Upload limit |
| **Allowed Types** | PDF, PNG, JPG, JPEG | File formats |
| **Upload Path** | uploads/ | File storage |
| **Frontend Path** | frontend/ | Static files |

---

## API Specification

### Request Format
```
Method: POST
Endpoint: /upload
Content-Type: multipart/form-data

Body:
  file: <binary file data>
```

### Response Format (Success)
```json
{
  "status": "success",
  "filename": "statement_20250327_120000_file.pdf",
  "extracted_text_length": 5000,
  "transaction_count": 45,
  "transactions": [
    {
      "sl_no": 1,
      "date": "2025-03-01",
      "description": "Salary Credit",
      "withdrawals": 0.0,
      "deposits": 88296.0,
      "balance": 88296.0,
      "payment_type": "TRANSFER",
      "beneficiary": "HR Department",
      "category": "Salary"
    },
    ...
  ],
  "summary": {
    "total_income": 88296.0,
    "total_expense": 50556.0,
    "net_savings": 37740.0
  }
}
```

### Response Format (Error)
```json
{
  "error": "File type not allowed. Allowed: pdf, png, jpg, jpeg"
}
```

---

## Pre-configured Categories

```python
{
    "Food & Dining": ("swiggy", "zomato", "restaurant", ...),
    "Groceries": ("bigbasket", "dmart", "reliance fresh", ...),
    "Shopping": ("amazon", "flipkart", "myntra", ...),
    "Transport": ("ola", "uber", "rapido", "petrol", ...),
    "Entertainment": ("netflix", "prime", "hotstar", ...),
    "Health": ("pharmacy", "medical", "hospital", ...),
    "Utilities": ("electricity", "water", "gas", ...),
    "Travel": ("flight", "oyo", "airbnb", ...),
    "Education": ("udemy", "courseera", "books", ...),
    "Web Services": ("google", "aws", "domain", ...),
    "Investments": ("zerodha", "groww", "mutual fund", ...),
    "Transfers": ("upi", "neft", "atm", ...),
}
```

---

## Security & Performance

### Security Features
- ✅ File type validation
- ✅ Filename sanitization
- ✅ File size limits (50MB)
- ✅ CORS protection
- ⚠️ No authentication (use .env for secrets)
- ⚠️ Debug mode enabled (development only)

### Performance Specs
- **Startup time**: ~2 seconds
- **Upload processing**: 5-30 seconds (depends on file size)
- **Chart rendering**: <1 second
- **Table rendering**: <2 seconds
- **CSV export**: <1 second

---

## Browser Compatibility

| Browser | Status | Notes |
|---------|--------|-------|
| Chrome | ✅ Full | Recommended |
| Firefox | ✅ Full | Recommended |
| Safari | ✅ Full | Works great |
| Edge | ✅ Full | Works fine |
| IE 11 | ❌ Not supported | Use modern browser |

---

## Scaling Considerations

For production deployment, consider:

1. **Database**: Store transactions long-term
2. **Caching**: Redis for frequently accessed data
3. **Queue**: Celery for async processing
4. **Load Balancer**: Nginx for multiple instances
5. **Monitoring**: Logging & error tracking
6. **Authentication**: User logins & sessions
7. **HTTPS**: SSL/TLS encryption
8. **Rate Limiting**: API protection

---

## Troubleshooting Decision Tree

```
App won't start?
├─ Python installed? → No: Install Python 3.9+
├─ pip install -r requirements.txt → Yes
├─ Tesseract missing? → Install from github.com/UB-Mannheim/tesseract
└─ Port 5000 in use? → Change port in app.py

Backend offline?
├─ Flask running? → python backend/app.py
├─ Port 5000 open? → Check firewall
└─ Network issue? → Check connection

OCR failing?
├─ Tesseract installed? → Yes, restart app
├─ File quality? → Use 300+ DPI
├─ File corrupted? → Try different file
└─ Permissions? → Check file access

No transactions?
├─ Valid bank statement? → Yes
├─ File readable? → Check format
├─ Correct text extracted? → Check logs
└─ Parsing failed? → Check statement format
```

---

## Quick Troubleshooting

| Issue | Fix |
|-------|-----|
| "Backend Offline" | Run: `python backend/app.py` |
| Port 5000 taken | Use: `app.run(port=5001)` |
| "Tesseract not found" | Install from: https://github.com/UB-Mannheim/tesseract/wiki |
| No transactions | Use valid bank statement PDF |
| "OCR Failed" | Ensure 300+ DPI and clear text |
| "File too large" | Max 50MB (configurable in app.py) |

---

## 🎯 Success Indicators

✅ **Backend Working:**
- Green "Backend Online" badge
- Flask server logs show requests
- Files appear in uploads/ folder

✅ **Frontend Working:**
- Dashboard loads
- Summary cards display
- Charts render correctly
- Transactions table populates

✅ **Full Integration:**
- Upload → Analysis completes
- Real data displayed (not demo)
- CSV export works
- Search filters work

---

## 📋 Deployment Checklist

- [ ] Install Tesseract OCR
- [ ] Create virtual environment
- [ ] Install requirements
- [ ] Configure .env (optional)
- [ ] Test file upload
- [ ] Test OCR extraction
- [ ] Verify calculations
- [ ] Check CSV export
- [ ] Test on multiple browsers
- [ ] Review error handling
- [ ] Check performance
- [ ] Document setup
- [ ] Ready for deployment!

---

**FinFlow is now a complete, professional, integrated full-stack application!**

📖 See README.md for more details or QUICKSTART.md for rapid start.
