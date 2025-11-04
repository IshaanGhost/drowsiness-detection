# Installing dlib - Step-by-Step Guide

## ✅ Model File Status
- ✅ **shape_predictor_68_face_landmarks.dat** - Downloaded and extracted (95.1 MB)

## Current Status
- ✅ All other packages installed
- ✅ Model file ready
- ❌ Only **dlib** remains

---

## Quick Install (If You Have Build Tools)

If you already have CMake and Visual C++ Build Tools installed:
```bash
pip install dlib
```

---

## Full Installation Guide

### Step 1: Install CMake (Required)

1. **Download CMake:**
   - Visit: https://cmake.org/download/
   - Click "Windows x64 Installer" (cmake-x.x.x-windows-x86_64.msi)

2. **Install CMake:**
   - Run the installer
   - ✅ **CRITICAL:** Check "Add CMake to system PATH for all users" or "Add CMake to system PATH for current user"
   - Complete the installation

3. **Verify Installation:**
   - Close and reopen your terminal/PowerShell
   - Run: `cmake --version`
   - You should see the version number (e.g., "cmake version 3.28.0")

**If you don't see the version, CMake is not in PATH - restart your terminal or add it manually.**

---

### Step 2: Install Visual C++ Build Tools (Required)

1. **Download Build Tools:**
   - Visit: https://visualstudio.microsoft.com/visual-cpp-build-tools/
   - Click "Download Build Tools"

2. **Install Build Tools:**
   - Run the installer (vs_buildtools.exe)
   - Select "C++ build tools" workload
   - ✅ Make sure these are checked:
     - MSVC v143 - VS 2022 C++ x64/x86 build tools
     - Windows 10/11 SDK (latest version)
     - CMake tools for Windows (optional, but helpful)
   - Click "Install"
   - **This will take 10-20 minutes and download ~6GB**

3. **Restart Your Computer:**
   - After installation, restart your computer (recommended)
   - Or at minimum, close and reopen your terminal

---

### Step 3: Install dlib

**After installing CMake and Build Tools:**

1. **Open a NEW terminal/PowerShell** (important - so PATH is refreshed)

2. **Navigate to your project:**
   ```bash
   cd "C:\Users\Ishaan\drowsiness detection"
   ```

3. **Install dlib:**
   ```bash
   pip install dlib
   ```
   
   This will take 5-10 minutes as it compiles from source.

4. **Verify Installation:**
   ```bash
   python check_requirements.py
   ```
   
   You should see: `[OK] dlib - INSTALLED`

---

## Troubleshooting

### "CMake is not installed"
- Make sure CMake is added to PATH during installation
- Restart terminal after installing CMake
- Verify with: `cmake --version`

### "Microsoft Visual C++ 14.0 or greater is required"
- Install Visual C++ Build Tools (see Step 2)
- Make sure you selected "C++ build tools" workload
- Restart computer after installation

### "CMake Error: Could not find compiler"
- Install Visual C++ Build Tools
- Restart terminal/computer
- Try running from a new terminal window

### "Failed building wheel for dlib"
- Make sure both CMake AND Visual C++ Build Tools are installed
- Restart your terminal
- Try: `pip install --upgrade pip` first
- Then: `pip install dlib`

### Still Having Issues?

1. **Check your Python version:**
   ```bash
   python --version
   ```
   You're using Python 3.13.3, which is very new. dlib should work, but if it doesn't:
   - Try installing from a conda environment (if you have Anaconda)
   - Or wait for pre-built wheels (may take time for Python 3.13)

2. **Try conda (if available):**
   ```bash
   conda install -c conda-forge dlib
   ```

---

## Alternative: Use Pre-built Wheels (If Available)

Sometimes pre-built wheels are available for specific Python versions:

```bash
# Try this first
pip install --upgrade pip
pip install dlib

# If that doesn't work, try searching for wheels
pip install dlib --only-binary :all:
```

**Note:** For Python 3.13, pre-built wheels may not be available yet, so compilation from source is likely required.

---

## Quick Test After Installation

Once dlib is installed, test the full application:

```bash
python check_requirements.py
```

All items should show `[OK]` except `simpleaudio` (which is optional).

Then try running:
```bash
python drowsiness_detector.py
```

---

## Estimated Time

- **CMake installation:** 2-3 minutes
- **Visual C++ Build Tools:** 15-20 minutes (download + install)
- **dlib compilation:** 5-10 minutes
- **Total:** ~30-40 minutes

Most of this is waiting for downloads and installations. The actual compilation of dlib is relatively quick if the build tools are set up correctly.

---

## Current Progress

✅ **Completed:**
- 5/6 Python packages installed
- Model file downloaded (95.1 MB)
- Webcam accessible
- Code updated to work without simpleaudio

❌ **Remaining:**
- dlib installation (requires build tools)

**You're 83% complete!** Just need to install the build tools and dlib.

