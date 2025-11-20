#!/bin/bash
# Start the Research Workflow Dashboard

echo "=================================================="
echo "  Research Workflow System - Dashboard Launcher"
echo "=================================================="
echo ""
echo "Starting dashboard..."
echo ""
echo "The dashboard will open at: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the dashboard"
echo ""

cd "$(dirname "$0")"
python -m streamlit run dashboard/app.py
