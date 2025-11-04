@echo off
echo ========================================
echo dlib Installation Helper for Windows
echo ========================================
echo.
echo This script will help you install dlib.
echo dlib requires CMake and Visual C++ Build Tools.
echo.

REM Check if CMake is installed
where cmake >nul 2>&1
if %errorlevel% neq 0 (
    echo [X] CMake is NOT installed or not in PATH
    echo.
    echo Please install CMake:
    echo 1. Download from: https://cmake.org/download/
    echo 2. Choose "Windows x64 Installer"
    echo 3. IMPORTANT: Check "Add CMake to system PATH" during installation
    echo 4. Restart this terminal after installation
    echo.
    echo Press any key to open CMake download page...
    pause >nul
    start https://cmake.org/download/
    exit /b 1
) else (
    echo [OK] CMake is installed
    cmake --version
    echo.
)

REM Check for Visual C++ Build Tools
echo Checking for Visual C++ Build Tools...
echo.
echo If you see errors below, you need to install Visual C++ Build Tools:
echo 1. Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
echo 2. Run installer
echo 3. Select "C++ build tools" workload
echo 4. Install (takes 10-20 minutes, ~6GB)
echo.

REM Try to install dlib
echo ========================================
echo Attempting to install dlib...
echo ========================================
echo.

pip install dlib

if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo [SUCCESS] dlib installed successfully!
    echo ========================================
    echo.
    echo Run: python check_requirements.py
    echo to verify all requirements are met.
) else (
    echo.
    echo ========================================
    echo [ERROR] dlib installation failed
    echo ========================================
    echo.
    echo Common issues:
    echo 1. CMake not in PATH - restart terminal after installing CMake
    echo 2. Visual C++ Build Tools not installed
    echo 3. Missing Windows SDK components
    echo.
    echo See INSTALL_WINDOWS.md for detailed troubleshooting.
)

echo.
pause

