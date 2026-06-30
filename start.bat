@echo off
title Clear Skin — VAPI Webhook Server
color 0A

echo ============================================================
echo   CLEAR SKIN — VAPI WEBHOOK SERVER
echo ============================================================
echo.
echo [STEP 1] Activating virtual environment...
call .venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Could not activate .venv. Run: python -m venv .venv
    pause
    exit /b 1
)

echo [STEP 2] Starting FastAPI server on port 8000...
echo.
echo  *** KEEP THIS WINDOW OPEN DURING YOUR CALL ***
echo  *** In a SECOND terminal, run:             ***
echo  ***   ngrok http 8000                      ***
echo  *** Then update the VAPI server URL        ***
echo.
echo ------------------------------------------------------------

cd api
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

pause
