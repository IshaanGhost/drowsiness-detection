# Drowsiness Detection System 👁️

A real-time drowsiness and fatigue detection system using computer vision and facial landmark detection. Monitors your eyes and mouth through your webcam to detect drowsiness (prolonged eye closure) and yawning, providing visual and audio alerts.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- 👁️ **Real-time Eye Tracking** - Detects prolonged eye closure (drowsiness)
- 😴 **Yawn Detection** - Monitors mouth opening patterns
- 🔊 **Audio Alerts** - Plays beep sound when drowsiness is detected
- 📊 **Visual Feedback** - Real-time EAR (Eye Aspect Ratio) and MAR (Mouth Aspect Ratio) values
- 🌐 **API Integration** - Optional API endpoint for logging alerts
- 🎨 **Visual Overlays** - Green contours around eyes, blue around mouth

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/IshaanGhost/drowsiness-detection.git
cd drowsiness-detection
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** `dlib` installation on Windows requires CMake and Visual C++ Build Tools. See [INSTALL_DLIB_GUIDE.md](INSTALL_DLIB_GUIDE.md) for detailed instructions.

### 3. Download Facial Landmark Model

Download the required model file:

```powershell
# Windows PowerShell
Invoke-WebRequest -Uri "http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2" -OutFile "shape_predictor_68_face_landmarks.dat.bz2"
```

Extract the `.bz2` file (use 7-Zip, WinRAR, or Python):
```python
import bz2
with open('shape_predictor_68_face_landmarks.dat.bz2', 'rb') as f_in:
    with open('shape_predictor_68_face_landmarks.dat', 'wb') as f_out:
        f_out.write(bz2.decompress(f_in.read()))
```

### 4. Run the Application

```bash
python drowsiness_detector.py
```

Press `q` to quit.

## 📋 Requirements

### Python Packages
- `opencv-python>=4.8.0`
- `dlib>=19.24.0`
- `numpy>=1.24.0`
- `scipy>=1.10.0`
- `requests>=2.31.0`
- `simpleaudio>=1.0.4` (optional - uses Windows beep if not available)

### System Requirements
- **OS:** Windows 10/11, Linux, or macOS
- **Python:** 3.7 or higher
- **Camera:** Any webcam supported by OpenCV
- **RAM:** At least 2GB available
- **CPU:** Modern processor for real-time processing

### Build Tools (Windows - for dlib)
- CMake (https://cmake.org/download/)
- Visual C++ Build Tools (https://visualstudio.microsoft.com/visual-cpp-build-tools/)

## 📖 Documentation

- **[QUICK_START.md](QUICK_START.md)** - Get running in 5 minutes
- **[INSTALL_DLIB_GUIDE.md](INSTALL_DLIB_GUIDE.md)** - Detailed dlib installation guide
- **[INSTALL_WINDOWS.md](INSTALL_WINDOWS.md)** - Windows-specific installation help
- **[INSTALLATION_STATUS.md](INSTALLATION_STATUS.md)** - Check installation progress

## 🎯 How It Works

The system uses **facial landmark detection** with dlib's 68-point face model to:

1. **Detect faces** in real-time from webcam feed
2. **Extract eye landmarks** (6 points per eye) and calculate Eye Aspect Ratio (EAR)
3. **Extract mouth landmarks** (8 points) and calculate Mouth Aspect Ratio (MAR)
4. **Trigger alerts** when:
   - Eyes closed for 30+ consecutive frames (~1 second)
   - Mouth open wide for 15+ consecutive frames (~0.5 seconds)

### Detection Metrics

- **EAR (Eye Aspect Ratio)**: Measures eye openness
  - Normal: 0.15-0.30
  - Closed: < 0.20
- **MAR (Mouth Aspect Ratio)**: Measures mouth openness
  - Normal: 0.20-0.50
  - Yawn: > 0.70

## ⚙️ Configuration

### Adjust Detection Sensitivity

Edit constants in `drowsiness_detector.py`:

```python
EYE_AR_THRESH = 0.20          # Lower = more sensitive
EYE_AR_CONSEC_FRAMES = 30     # Higher = requires longer closure
MAR_THRESH = 0.70             # Lower = more sensitive to yawns
MAR_CONSEC_FRAMES = 15        # Higher = requires longer yawn
```

### API Integration

Configure API endpoint in `drowsiness_detector.py`:

```python
API_URL = "http://your-api-endpoint/alerts"
```

The API receives POST requests with JSON payload:
```json
{
  "timestamp": "2025-01-XXTXX:XX:XX.XXXXXX",
  "alert_type": "Drowsiness",
  "severity": "High",
  "details": "Eyes closed for 30 frames (EAR: 0.15)"
}
```

### Custom Alert Sound

Place a `.wav` file named `alert.wav` in the project directory. If not found, the system uses Windows beep.

## 🔧 Troubleshooting

### Check Installation Status

```bash
python check_requirements.py
```

### Common Issues

**Webcam not opening:**
- Check camera permissions
- Ensure no other app is using the camera
- Try different camera index: `cv2.VideoCapture(1)`

**dlib installation fails:**
- Install CMake and Visual C++ Build Tools (see [INSTALL_DLIB_GUIDE.md](INSTALL_DLIB_GUIDE.md))
- Try conda: `conda install -c conda-forge dlib`

**Poor detection accuracy:**
- Ensure good lighting
- Keep face 1-3 feet from camera
- Adjust thresholds if needed

**Shape predictor not found:**
- Download from: http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2
- Extract and place in project directory

## 📁 Project Structure

```
drowsiness-detection/
├── drowsiness_detector.py      # Main application
├── check_requirements.py       # Installation checker
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── QUICK_START.md             # Quick start guide
├── INSTALL_DLIB_GUIDE.md      # dlib installation guide
├── INSTALL_WINDOWS.md         # Windows installation help
├── INSTALLATION_STATUS.md      # Installation status tracker
├── setup.bat                   # Windows setup script
└── install_dlib.bat           # dlib installation helper
```

## 🎨 Visual Features

- **Green polygons** around eyes
- **Blue polygon** around mouth
- **Real-time EAR/MAR values** displayed on screen
- **"ALERT: FATIGUE!"** message in red when drowsiness detected

## 📝 License

This project is open source and available under the MIT License.

## 👤 Author

**Ishaan Ghosh**
- GitHub: [@IshaanGhost](https://github.com/IshaanGhost)
- Portfolio: https://ishaan-ghosh-portfolio.lovable.app
- LinkedIn: [ishaan-ghosh-120110249](https://linkedin.com/in/ishaan-ghosh-120110249)

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/IshaanGhost/drowsiness-detection/issues).

## ⭐ Acknowledgments

- dlib library for facial landmark detection
- OpenCV for computer vision capabilities
- scipy for distance calculations

---

**Made with ❤️ for safety and awareness**
