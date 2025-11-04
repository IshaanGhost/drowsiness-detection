#!/usr/bin/env python
"""
Check if all requirements for the drowsiness detection system are met.
"""

import sys
import os

print("=" * 60)
print("Drowsiness Detection System - Requirements Check")
print("=" * 60)
print()

# Check Python packages
print("1. CHECKING PYTHON PACKAGES:")
print("-" * 60)

packages = {
    'cv2': 'opencv-python',
    'dlib': 'dlib',
    'numpy': 'numpy',
    'scipy': 'scipy',
    'requests': 'requests',
    'simpleaudio': 'simpleaudio'  # Optional - app uses winsound if not available
}

missing_packages = []
installed_packages = []

for module_name, package_name in packages.items():
    try:
        if module_name == 'cv2':
            __import__('cv2')
        else:
            __import__(module_name)
        print(f"  [OK] {package_name:20s} - INSTALLED")
        installed_packages.append(package_name)
    except ImportError:
        if module_name == 'simpleaudio':
            print(f"  [~] {package_name:20s} - MISSING (optional, uses Windows beep)")
        else:
            print(f"  [X] {package_name:20s} - MISSING")
            missing_packages.append(package_name)

print()

# Check for shape predictor file
print("2. CHECKING FILES:")
print("-" * 60)

shape_predictor = "shape_predictor_68_face_landmarks.dat"
if os.path.exists(shape_predictor):
    file_size = os.path.getsize(shape_predictor) / (1024 * 1024)  # Size in MB
    print(f"  [OK] {shape_predictor} - FOUND ({file_size:.1f} MB)")
    shape_predictor_found = True
else:
    print(f"  [X] {shape_predictor} - MISSING")
    print(f"    -> Download from: http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2")
    shape_predictor_found = False

# Check for optional alert sound
alert_sound = "alert.wav"
if os.path.exists(alert_sound):
    print(f"  [OK] {alert_sound} - FOUND (optional)")
else:
    print(f"  [~] {alert_sound} - NOT FOUND (optional, will use system beep)")

print()

# Check webcam access
print("3. CHECKING WEBCAM ACCESS:")
print("-" * 60)

try:
    import cv2
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        ret, frame = cap.read()
        if ret:
            print("  [OK] Webcam is accessible")
            cap.release()
            webcam_ok = True
        else:
            print("  [X] Webcam opened but cannot read frames")
            webcam_ok = False
            cap.release()
    else:
        print("  [X] Cannot open webcam (may be in use by another application)")
        webcam_ok = False
except Exception as e:
    print(f"  [X] Webcam check failed: {e}")
    webcam_ok = False

print()

# Summary
print("=" * 60)
print("SUMMARY:")
print("=" * 60)

all_ok = True

if missing_packages:
    print(f"[X] Missing required Python packages: {', '.join(missing_packages)}")
    if 'dlib' in missing_packages:
        print(f"    -> dlib requires CMake and Visual C++ Build Tools")
        print(f"    -> See INSTALL_WINDOWS.md for detailed instructions")
    else:
        print(f"    -> Install with: pip install -r requirements.txt")
    all_ok = False
else:
    print("[OK] All required Python packages are installed")

if not shape_predictor_found:
    print("[X] Facial landmark model file is missing")
    all_ok = False
else:
    print("[OK] Facial landmark model file found")

if not webcam_ok:
    print("[!] Webcam may not be accessible (check camera permissions)")
else:
    print("[OK] Webcam is accessible")

print()

if all_ok and webcam_ok:
    print("[SUCCESS] ALL REQUIREMENTS MET! You can run the application:")
    print("         python drowsiness_detector.py")
elif all_ok:
    print("[WARNING] Requirements mostly met, but webcam may need attention")
else:
    print("[ERROR] Some requirements are missing. Please install them first.")

print("=" * 60)

