# AI Fraud Shield Backend Startup Script
Write-Host "🚀 Starting AI Fraud Shield Backend..." -ForegroundColor Cyan

# Check if python is installed
if (!(Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Error: Python not found. Please install Python 3.9+" -ForegroundColor Red
    exit
}

# Install dependencies if needed
Write-Host "📦 Checking dependencies..." -ForegroundColor Yellow
pip install -r backend/requirements.txt

# Run the FastAPI server
Write-Host "🔥 Server launching on http://localhost:8000" -ForegroundColor Green
python -m uvicorn backend.app.main:app --reload --port 8000
