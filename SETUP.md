# FinFlow - Step-by-Step Setup Guide

This guide will help you set up and run the FinFlow Bank Statement Analyzer on your machine.

## Prerequisites

Before starting, ensure you have:
- **Python 3.9 or higher** - https://www.python.org/downloads/
- **Tesseract OCR** - https://github.com/UB-Mannheim/tesseract/wiki
- **pip** (comes with Python)
- **Git** (optional, for version control)

## Step 1: Install Tesseract OCR

### Windows
1. Download installer: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer (tesseract-ocr-w64.exe)
3. Install to default location: `C:\Program Files\Tesseract-OCR`
4. The backend is pre-configured to use this path

### macOS
```bash
brew install tesseract
```

### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

### Linux (Fedora/CentOS)
```bash
sudo yum install tesseract
```

## Step 2: Clone or Extract Project

### Option A: Using Git
```bash
git clone <repository-url> bank
cd bank
```

### Option B: Extract ZIP
1. Extract the project ZIP file
2. Open terminal/command prompt
3. Navigate to the extracted folder

```bash
cd path/to/bank
```

## Step 3: Create Virtual Environment

This isolates project dependencies from your system Python.

### Windows (PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Windows (Command Prompt)
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

### macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal prompt.

## Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Flask (web framework)
- pandas (data processing)
- pytesseract (OCR interface)
- Pillow (image processing)
- And other dependencies

**Installation time**: ~2-5 minutes (first time)

## Step 5: Configure Environment (Optional)

If you want to use AI-powered extraction:

1. Create `.env` file in project root (copy from `.env.example`)
2. Add your Groq API key:
   ```
   GROQ_API_KEY=your_key_here
   ```

Without this, the app will use rule-based extraction (still works great).

## Step 6: Run the Application

### Easy Method (Recommended)
```bash
python run.py
```

### Manual Method
```bash
python backend/app.py
```

You'll see output like:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

## Step 7: Access the Dashboard

Open your web browser and go to:
```
http://127.0.0.1:5000
```

You should see the FinFlow dashboard with:
- Summary cards (empty initially)
- Upload zone
- Navigation buttons

## Step 8: Upload & Analyze

1. Click "📂 Upload Statement"
2. Select a bank statement file (PDF, PNG, or JPG)
3. Click "✨ Analyze" button
4. Wait for processing (usually 5-30 seconds depending on file size)
5. View results:
   - Summary cards with totals
   - Spending breakdown chart
   - Transaction table with categories

## Troubleshooting

### Virtual Environment Issues

**Problem**: `venv` command not found
**Solution**: 
- Windows: Use `python -m venv venv`
- Mac/Linux: Use `python3 -m venv venv`

**Problem**: Can't activate venv
**Solution**: Check file permissions or try creating a new venv

### Flask Server Won't Start

**Problem**: "Address already in use"
**Solution**: 
- Another app is using port 5000
- Change port in `backend/app.py` line: `app.run(port=5001)`

**Problem**: "ModuleNotFoundError"
**Solution**: Ensure venv is activated and dependencies installed

### Tesseract Not Found

**Problem**: "tesseract is not installed or it's not in your PATH"
**Solution**:
- Verify installation: Run `tesseract --version` in terminal
- Windows users: Reboot after installation
- Update path in `bankstatement/utils/ocr_utils.py` if installed elsewhere

### File Upload Issues

**Problem**: "No transactions found"
**Solution**: 
- Ensure file is a valid bank statement
- Try scanned PDF version of digital PDF
- Check image quality (min 300 DPI)

**Problem**: "OCR Failed"
**Solution**:
- File might be password-protected
- Try converting to high-quality image (300+ DPI)
- Check file size (max 50MB)

## Project Structure After Setup

```
bank/
├── venv/                         # Virtual environment (created)
├── backend/
│   └── app.py                   # Flask server
├── frontend/
│   ├── index.html               # Dashboard
│   ├── style.css                # Styling
│   └── script.js                # Frontend logic
├── bankstatement/
│   └── utils/                   # Processing modules
├── uploads/                     # Uploaded files (created after first use)
├── .env                         # Environment variables (optional)
├── .env.example                 # Example env file
├── requirements.txt             # Dependencies
├── run.py                       # Quick start script
├── README.md                    # Main documentation
└── SETUP.md                     # This file
```

## Running Commands Reference

### Start the server
```bash
python run.py
# or
python backend/app.py
```

### Install packages
```bash
pip install -r requirements.txt
```

### Upgrade pip
```bash
pip install --upgrade pip
```

### Deactivate virtual environment
```bash
deactivate
```

## What to Do When You're Done

1. **Stop the server**: Press `Ctrl+C`
2. **Deactivate venv**: Run `deactivate`
3. **Save data**: Transactions are saved in `uploads/` folder

## Next Steps

1. **Customize categories**: Edit `bankstatement/utils/categorizer.py`
2. **Adjust OCR settings**: Edit `bankstatement/utils/ocr_utils.py`
3. **Deploy**: See production deployment guide (create DEPLOY.md)

## Getting Help

If you encounter issues:

1. **Check logs**: Look at terminal output for error messages
2. **Verify installation**: Run `python -c "import flask; print('Flask OK')"`
3. **Test Tesseract**: Run `tesseract --version` in terminal
4. **Check ports**: Run `netstat -tuln | grep 5000` (Mac/Linux) or `netstat -ano | findstr 5000` (Windows)

## System Requirements

| Component | Requirement |
|-----------|-------------|
| OS | Windows, macOS, Linux |
| Python | 3.9+ |
| RAM | 2GB minimum (4GB recommended) |
| Disk | 500MB for project + dependencies |
| Tesseract | Required for OCR |

## Performance Tips

- **Large files** (>20MB): May take 1-2 minutes to process
- **Network**: Ensure stable internet if using AI features
- **Browser**: Chrome/Firefox recommended for best UI experience

---

**Setup complete!** 🎉 

Your FinFlow app should now be running at http://127.0.0.1:5000

For issues, check the README.md troubleshooting section.
