#!/usr/bin/env python3
"""
Quick start script for FinFlow Bank Statement Analyzer
"""

import os
import sys
import subprocess
from pathlib import Path

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def run_command(cmd, description=""):
    """Run a system command"""
    if description:
        print(f"🔧 {description}")
    try:
        result = subprocess.run(cmd, check=True, shell=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed: {e}")
        return False

def main():
    print_header("FinFlow - Bank Statement Analyzer Setup")
    
    # Check Python version
    print(f"📍 Python Version: {sys.version.split()[0]}")
    if sys.version_info < (3, 9):
        print("❌ Python 3.9+ required")
        sys.exit(1)
    
    # Navigate to project root
    project_root = Path(__file__).parent
    os.chdir(project_root)
    print(f"📁 Project Directory: {project_root}\n")
    
    # Check virtual environment
    venv_path = project_root / ".venv"
    if sys.prefix == sys.base_prefix:
        print("⚠️  Virtual environment not detected")
        print(f"💡 Recommended: python -m venv .venv")
        if sys.platform == "win32":
            print(f"   Then: .venv\\Scripts\\activate")
        else:
            print(f"   Then: source .venv/bin/activate")
    else:
        print("✅ Virtual environment active")
    
    print()
    
    # Check dependencies
    print_header("Checking Dependencies")
    try:
        import flask
        print("✅ Flask installed")
    except ImportError:
        print("❌ Flask not installed")
        print("   Run: pip install -r requirements.txt")
        sys.exit(1)
    
    try:
        import pytesseract
        print("✅ pytesseract installed")
    except ImportError:
        print("❌ pytesseract not installed")
        print("   Run: pip install -r requirements.txt")
    
    # Check Tesseract
    try:
        result = subprocess.run(
            r'"C:\Program Files\Tesseract-OCR\tesseract.exe" --version',
            shell=True,
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print("✅ Tesseract OCR installed")
        else:
            print("⚠️  Tesseract OCR not found at default location")
            print("   Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki")
            print("   Mac: brew install tesseract")
            print("   Linux: sudo apt-get install tesseract-ocr")
    except:
        print("⚠️  Tesseract OCR check failed")
    
    print()
    
    # Start server
    print_header("Starting FinFlow Backend")
    print("🚀 Starting Flask server on http://127.0.0.1:5000")
    print("📂 Frontend: http://127.0.0.1:5000")
    print("📡 API: http://127.0.0.1:5000/api/health")
    print("\n💡 Press Ctrl+C to stop the server\n")
    
    backend_path = project_root / "backend" / "app.py"
    subprocess.run([sys.executable, str(backend_path)])

if __name__ == "__main__":
    main()
