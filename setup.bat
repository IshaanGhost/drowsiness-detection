@echo off
echo ========================================
echo Drowsiness Detection System - Setup
echo ========================================
echo.

echo Step 1: Installing Python dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo Step 2: Checking for shape_predictor_68_face_landmarks.dat...
if exist "shape_predictor_68_face_landmarks.dat" (
    echo Shape predictor file found!
) else (
    echo WARNING: Shape predictor file not found.
    echo.
    echo Please download it manually:
    echo 1. Visit: http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2
    echo 2. Extract the .bz2 file to get shape_predictor_68_face_landmarks.dat
    echo 3. Place it in this directory: %CD%
    echo.
    echo Or use PowerShell to download (run as Administrator if needed):
    echo powershell -Command "Invoke-WebRequest -Uri 'http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2' -OutFile 'shape_predictor_68_face_landmarks.dat.bz2'"
)
echo.

echo Step 3: Setup complete!
echo.
echo To run the application, use:
echo   python drowsiness_detector.py
echo.
pause

