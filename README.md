# FinFlow - Bank Statement Analyzer

A unified full-stack application for analyzing bank statements with OCR, AI extraction, and interactive visualization.

## 🎯 Features

✅ **End-to-End Workflow**
- Upload bank statement (PDF, PNG, JPG)
- Automatic OCR extraction
- Parse transactions into structured format
- Categorize spending automatically
- Generate insights and visualizations

✅ **Backend & Frontend Connected**
- Flask backend with REST API
- Modern, responsive HTML/CSS/JS frontend
- Real-time processing with loading states
- Interactive charts and transaction tables

✅ **Smart Processing**
- Tesseract OCR for scanned PDFs
- Rule-based + AI transaction extraction
- Automatic category detection (Food, Transport, etc.)
- Payment type & beneficiary detection
- CSV export support

## 📁 Project Structure

```
bank/
├── backend/                    # Flask API server
│   └── app.py                 # Main Flask application
│
├── frontend/                  # Web dashboard
│   ├── index.html            # Main dashboard UI
│   ├── style.css             # Styling
│   └── script.js             # Frontend logic
│
├── bankstatement/            # Business logic utilities
│   ├── utils/                # Extraction & processing modules
│   │   ├── ocr_utils.py      # Tesseract OCR wrapper
│   │   ├── pdf_utils.py      # PDF processing
│   │   ├── parser.py         # Transaction parsing
│   │   ├── categorizer.py    # Category detection
│   │   ├── transformer.py    # Data structuring
│   │   ├── validator.py      # Bank statement validation
│   │   ├── insights.py       # Analytics functions
│   │   └── ai_extractor.py   # AI-powered extraction
│   ├── data/                 # Data files
│   └── requirements.txt       # (Original Streamlit deps)
│
├── uploads/                  # Uploaded files storage
├── requirements.txt          # Project dependencies
├── README.md                 # This file
└── SETUP.md                  # Detailed setup guide
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.9+** installed on your system
- **Tesseract OCR** installed (required for scanning PDFs)
- **pip** package manager

### 1. Install Tesseract OCR

**Windows:**
- Download installer: https://github.com/UB-Mannheim/tesseract/wiki
- Install to: `C:\Program Files\Tesseract-OCR`
- The path is already configured in `bankstatement/utils/ocr_utils.py`

**Mac:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

### 2. Setup Python Environment

```bash
# Navigate to project directory
cd bank

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Run the Application

```bash
# Start the backend server
python backend/app.py
```

The application will be available at: **http://127.0.0.1:5000**

## 📖 Usage Guide

### Upload & Analyze

1. **Open the Dashboard**
   - Go to http://127.0.0.1:5000
   - You'll see the FinFlow dashboard

2. **Upload Statement**
   - Click "📂 Upload Statement" button
   - Select a PDF, PNG, or JPG file
   - Or drag & drop the file onto the upload zone

3. **Analyze**
   - Click "✨ Analyze" button
   - Wait for processing to complete
   - See loading indicator during analysis

4. **View Results**
   - **Summary Cards**: Total income, expenses, net savings
   - **Spending Chart**: Visual breakdown by category
   - **Categories Sidebar**: Top spending categories
   - **Transaction Table**: Detailed transaction list with search
   - **Download**: Export transactions as CSV

### Features

**Search & Filter**
- Use search box to filter transactions
- Searches across date, description, category

**Categories**
- Automatic categorization (Food, Shopping, Transport, etc.)
- Customizable category rules in `bankstatement/utils/categorizer.py`

**Data Export**
- Download all transactions as CSV
- Click "⬇️ Download CSV" button

## 🔧 API Endpoints

### Public Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Serve frontend dashboard |
| GET | `/api/health` | Health check (returns JSON status) |
| POST | `/upload` | Upload and process statement |
| POST | `/api/download-csv` | Generate CSV from transactions |

### Upload Request

```bash
curl -X POST http://127.0.0.1:5000/upload \
  -F "file=@statement.pdf"
```

### Response

```json
{
  "status": "success",
  "filename": "statement_20250327_120000_myfile.pdf",
  "extracted_text_length": 5000,
  "transaction_count": 45,
  "summary": {
    "total_income": 88296.00,
    "total_expense": 50556.00,
    "net_savings": 37740.00
  },
  "transactions": [
    {
      "sl_no": 1,
      "date": "2025-03-01",
      "description": "Salary Credit",
      "withdrawals": 0.0,
      "deposits": 88296.00,
      "balance": 88296.00,
      "category": "Salary",
      "payment_type": "TRANSFER",
      "beneficiary": "N/A"
    },
    ...
  ]
}
```

## 🛠️ Configuration

### Customize Categories

Edit `bankstatement/utils/categorizer.py`:

```python
CATEGORY_KEYWORDS: dict[str, tuple[str, ...]] = {
    "Food & Dining": ("swiggy", "zomato", "restaurant", ...),
    "Your Category": ("keyword1", "keyword2", ...),
    # Add more categories as needed
}
```

### Adjust OCR Settings

Edit `bankstatement/utils/ocr_utils.py`:

```python
# Tesseract path (Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Or update to your installation path
```

### AI Extraction (Optional)

To enable AI-powered extraction, set GROQ API key:

```bash
# Create .env file in project root
echo "GROQ_API_KEY=your_groq_api_key" > .env
```

## 📊 Sample Workflow

1. **Upload** a PDF bank statement
2. **OCR** automatically extracts text
3. **Parser** identifies transactions
4. **Categorizer** assigns spending categories
5. **Transformer** structures data into table format
6. **Dashboard** displays interactive visualizations

## 🐛 Troubleshooting

### "Backend Offline" Error
- Ensure Flask server is running: `python backend/app.py`
- Check if port 5000 is not in use
- Try accessing http://127.0.0.1:5000 directly

### "Tesseract not found"
- Verify Tesseract OCR is installed
- Update path in `bankstatement/utils/ocr_utils.py`
- Windows users: Install from https://github.com/UB-Mannheim/tesseract/wiki

### "No transactions found"
- Check if file is a valid bank statement
- Try different file format (PDF, PNG, JPG)
- Ensure text is readable/not heavily corrupted

### "OCR Failed"
- Check image quality (min 300 DPI recommended)
- Ensure file is not encrypted or password-protected
- Try converting PDF to images first

## 📝 Environment Variables

Create `.env` file in project root:

```env
# Optional - for AI extraction features
GROQ_API_KEY=your_groq_api_key_here

# Flask configuration
FLASK_ENV=development
FLASK_DEBUG=True
```

## 🔐 Security Notes

- Files are stored in `uploads/` folder with timestamp naming
- No sensitive data is logged or transmitted externally (unless using AI features)
- For production: Add authentication, HTTPS, rate limiting
- For production: Use environment-based configuration

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| Flask 3.0.0 | Web framework |
| Flask-CORS 4.0.0 | Cross-origin requests |
| pandas 2.1.4 | Data manipulation |
| Pillow 10.1.0 | Image processing |
| pytesseract 0.3.10 | OCR interface |
| pdf2image 1.16.3 | PDF to image conversion |
| PyMuPDF 1.23.8 | PDF text extraction |
| groq 0.4.2 | AI extraction (optional) |

## 🚀 Performance Tips

1. **Large Files**: Keep bank statements under 50MB
2. **OCR Speed**: GPU acceleration available with Tesseract, if configured
3. **Database**: For high volume, consider adding database layer
4. **Caching**: Add Redis for transaction caching (if scaling)

## 📚 Documentation

Detailed documentation files:

- `SETUP.md` - Detailed setup guide
- `API.md` - API reference (create if needed)
- `CONTRIBUTE.md` - Contributing guidelines (create if needed)

## 🎯 Future Enhancements

- [ ] Database storage for historical analysis
- [ ] User authentication & multi-user support
- [ ] Advanced reporting & trend analysis
- [ ] Budget alerts & spending predictions
- [ ] Multi-language OCR support
- [ ] Mobile app integration
- [ ] Real-time notifications
- [ ] Advanced PDF parsing (multi-page optimization)

## 📄 License

This project is provided as-is for educational purposes.

## 🤝 Support

For issues, questions, or suggestions:
1. Check the troubleshooting section
2. Review API responses for error messages
3. Check Flask server logs for backend errors
4. Verify Tesseract OCR installation

---

**FinFlow** - Transform your bank statements into financial intelligence! 💎
