# Quick Start Guide - Get Running in 5 Minutes

## Step 1: Install Python Dependencies

Open PowerShell or Command Prompt in this directory and run:

```bash
pip install -r requirements.txt
```

**OR** run the setup script:
```bash
setup.bat
```

**Note:** If `dlib` installation fails on Windows:
- Install Visual Studio Build Tools: https://visualstudio.microsoft.com/visual-cpp-build-tools/
- Or try: `pip install cmake` first, then `pip install dlib`

## Step 2: Download the Facial Landmark Model

You need to download `shape_predictor_68_face_landmarks.dat`. Choose one method:

### Method A: Direct Download (Recommended)

1. **Download the file:**
   - Visit: http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2
   - Or use PowerShell:
     ```powershell
     Invoke-WebRequest -Uri "http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2" -OutFile "shape_predictor_68_face_landmarks.dat.bz2"
     ```

2. **Extract the .bz2 file:**
   - If you have 7-Zip: Right-click → 7-Zip → Extract Here
   - If you have WinRAR: Right-click → Extract Here
   - Or use PowerShell (Windows 10+):
     ```powershell
     # PowerShell extraction
     Add-Type -AssemblyName System.IO.Compression.FileSystem
     $inFile = "shape_predictor_68_face_landmarks.dat.bz2"
     $outFile = "shape_predictor_68_face_landmarks.dat"
     # Note: .NET doesn't natively support .bz2, you'll need 7-Zip or similar
     ```

3. **Place the extracted file** in this directory (same folder as `drowsiness_detector.py`)

### Method B: Alternative Download Sites

If dlib.net is slow, try:
- Search for "shape_predictor_68_face_landmarks.dat" on GitHub
- Many repositories host this file directly

## Step 3: (Optional) Add Custom Alert Sound

If you want a custom alert sound instead of the system beep:
- Place a `.wav` file named `alert.wav` in this directory

## Step 4: Run the Application

```bash
python drowsiness_detector.py
```

## Step 5: Test It!

1. **A webcam window will open** - make sure your camera is accessible
2. **Sit in front of your webcam** (1-3 feet away, good lighting)
3. **You'll see:**
   - Green contours around your eyes
   - Blue contours around your mouth
   - EAR and MAR values displayed
4. **Test drowsiness detection:** Close your eyes for ~1 second
5. **Test yawn detection:** Open your mouth wide for ~0.5 seconds
6. **Press 'q' to quit**

## Troubleshooting

### "Could not open webcam"
- Check camera permissions in Windows Settings
- Make sure no other app is using the camera
- Try changing `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)` in the script

### "Shape predictor not found"
- Verify the file is named exactly: `shape_predictor_68_face_landmarks.dat`
- Check it's in the same folder as `drowsiness_detector.py`
- File should be ~99 MB when extracted

### "Module not found" errors
- Run `pip install -r requirements.txt` again
- Make sure you're using the correct Python environment

### Poor detection
- Improve lighting on your face
- Sit closer to the camera (1-3 feet)
- Remove glasses if they interfere
- Adjust thresholds in the script if needed

## Next Steps (Optional)

1. **Configure API alerts:** Edit `API_URL` in `drowsiness_detector.py` if you want to log alerts
2. **Adjust sensitivity:** Modify `EYE_AR_THRESH` and `MAR_THRESH` constants
3. **Customize alerts:** Add your own `alert.wav` file

## You're Ready!

Once you see the webcam window with face detection working, you're all set! 🎉

