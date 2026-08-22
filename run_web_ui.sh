#!/bin/bash
# Quick Start Script for Web UI

echo "🚀 Starting Prompt Evaluator Web UI..."
echo ""
echo "Step 1: Checking virtual environment..."

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo ""
echo "Step 2: Installing/Updating dependencies..."
pip install -q -r requirements.txt 2>/dev/null || true

echo ""
echo "Step 3: Starting web server..."
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✓ Prompt Evaluator Web UI is ready!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📍 Open your browser and go to:"
echo "   → http://localhost:5000"
echo ""
echo "🛑 To stop the server, press Ctrl+C"
echo ""

python3 web_app.py
