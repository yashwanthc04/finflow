#!/bin/bash
# FinFlow - Quick Start Script for Mac/Linux

echo ""
echo "========================================"
echo "  FinFlow - Bank Statement Analyzer"
echo "========================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 not found. Please install Python 3.9+"
    exit 1
fi

# Check venv
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate venv
echo "Activating virtual environment..."
source venv/bin/activate

# Check dependencies
if ! python -c "import flask" 2>/dev/null; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

# Start server
echo ""
echo "Starting FinFlow Backend..."
echo "Dashboard: http://127.0.0.1:5000"
echo ""
python backend/app.py
