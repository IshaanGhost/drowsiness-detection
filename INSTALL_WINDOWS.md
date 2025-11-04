# Windows Installation Guide - Fixing Build Errors

## Problem
You're seeing errors because `dlib` and `simpleaudio` require C++ build tools to compile from source.

## Good News!
The application **works without simpleaudio** - it will use Windows' built-in beep sound instead.

## Solution Options

### Option 1: Install Build Tools (Recommended for dlib)

**Step 1: Install CMake**
1. Download CMake from: https://cmake.org/download/
2. Choose "Windows x64 Installer"
3. **IMPORTANT:** During installation, check "Add CMake to system PATH"
4. Restart your terminal/PowerShell after installation

**Step 2: Install Visual C++ Build Tools**
1. Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
2. Run the installer
3. Select "C++ build tools" workload
4. Install (this may take 10-20 minutes, ~6GB download)

**Step 3: Install Python packages**
```bash
pip install -r requirements.txt
```

### Option 2: Use Pre-built Wheels (Easier, but may not work for all Python versions)

Try installing dlib from a pre-built wheel:
```bash
pip install opencv-python numpy scipy requests
pip install dlib-binary  # Alternative package with pre-built binaries
```

Or try conda (if you have Anaconda/Miniconda):
```bash
conda install -c conda-forge dlib opencv numpy scipy requests
```

### Option 3: Minimal Installation (Works Now!)

Since `simpleaudio` is optional, you can skip it and install the rest:

```bash
# Install packages that don't need compilation
pip install opencv-python numpy scipy requests

# For dlib, you have two choices:
# A) Install build tools (see Option 1 above), then:
pip install dlib

# B) Try pre-built wheel (may work for your Python version):
pip install dlib-binary
```

**Note:** The app will work with just `winsound` (Windows built-in) for audio alerts, so you can skip `simpleaudio` entirely!

## Quick Check After Installation

Run the requirements checker:
```bash
python check_requirements.py
```

## What You Need Minimum

**Absolute minimum to run:**
- ✅ opencv-python
- ✅ numpy  
- ✅ scipy
- ✅ requests
- ✅ dlib (this is the tricky one - needs build tools OR pre-built wheel)
- ✅ shape_predictor_68_face_landmarks.dat file

**Optional:**
- ⚪ simpleaudio (app works without it using Windows beep)

## If You Can't Install dlib

Unfortunately, `dlib` is essential for facial landmark detection. If you can't install it:
1. Try Option 2 (pre-built wheels or conda)
2. Install the build tools (Option 1) - this is the most reliable solution
3. Consider using a different face detection library (would require code changes)

## Current Status

Based on your installation attempt:
- ✅ opencv-python - Installing successfully
- ✅ numpy - Installing successfully  
- ✅ scipy - Installing successfully
- ✅ requests - Already installed
- ❌ dlib - Needs CMake + Visual C++ Build Tools
- ❌ simpleaudio - Optional (can skip, uses Windows beep)

**Next step:** Install CMake and Visual C++ Build Tools, then run `pip install dlib` again.

