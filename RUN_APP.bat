@echo off
echo.
echo ════════════════════════════════════════════════════════════════
echo    ⚡ DATALYTICS - Startup Intelligence Dashboard
echo    Launching Streamlit Application...
echo ════════════════════════════════════════════════════════════════
echo.

REM Check if Python is installed
python --version > nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python from https://www.python.org
    pause
    exit /b 1
)

REM Check if pip packages are installed
python -c "import streamlit; import plotly" > nul 2>&1
if errorlevel 1 (
    echo 📦 Installing dependencies...
    pip install -q -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install dependencies
        pause
        exit /b 1
    )
    echo ✅ Dependencies installed successfully!
)

echo.
echo 🚀 Starting DATALYTICS...
echo.
echo 💻 Open your browser and go to: http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.

REM Run the app
streamlit run app.py

pause
