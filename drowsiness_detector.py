import cv2
import dlib
import numpy as np
from scipy.spatial.distance import euclidean
import requests
from datetime import datetime
import os

# Try to import simpleaudio, but use winsound as fallback on Windows
try:
    import simpleaudio as sa
    SIMPLEAUDIO_AVAILABLE = True
except ImportError:
    SIMPLEAUDIO_AVAILABLE = False
    # winsound is built-in on Windows, no import needed

# Initialize dlib face detector and shape predictor
detector = dlib.get_frontal_face_detector()

# Load the shape predictor model
# Note: You need to download shape_predictor_68_face_landmarks.dat
# and place it in the same directory or update the path below
PREDICTOR_PATH = "shape_predictor_68_face_landmarks.dat"
if not os.path.exists(PREDICTOR_PATH):
    print(f"Warning: {PREDICTOR_PATH} not found. Please download it from dlib.net")
    print("The script will still run but face landmark detection will fail.")
predictor = dlib.shape_predictor(PREDICTOR_PATH)

# Constants
EYE_AR_THRESH = 0.20
EYE_AR_CONSEC_FRAMES = 30
MAR_THRESH = 0.70
MAR_CONSEC_FRAMES = 15
API_URL = "http://your-local-api/alerts"

# Audio alert file path (optional - will use system beep if not found)
ALERT_SOUND_PATH = "alert.wav"


def eye_aspect_ratio(eye):
    """
    Calculate the Eye Aspect Ratio (EAR) using Euclidean distances.
    
    EAR = (|p2-p6| + |p3-p5|) / (2 * |p1-p4|)
    where p1-p6 are the 6 eye landmarks
    
    Args:
        eye: Array of 6 eye landmark points
    
    Returns:
        float: Eye Aspect Ratio value
    """
    # Calculate the vertical distances
    vertical_1 = euclidean(eye[1], eye[5])
    vertical_2 = euclidean(eye[2], eye[4])
    
    # Calculate the horizontal distance
    horizontal = euclidean(eye[0], eye[3])
    
    # Calculate EAR
    ear = (vertical_1 + vertical_2) / (2.0 * horizontal)
    
    return ear


def mouth_aspect_ratio(mouth):
    """
    Calculate the Mouth Aspect Ratio (MAR) using Euclidean distances.
    
    MAR = (|p2-p8| + |p3-p7| + |p4-p6|) / (3 * |p1-p5|)
    where p1-p8 are the 8 mouth landmarks
    
    Args:
        mouth: Array of 8 mouth landmark points (outer mouth points)
    
    Returns:
        float: Mouth Aspect Ratio value
    """
    # Calculate the vertical distances
    vertical_1 = euclidean(mouth[1], mouth[7])
    vertical_2 = euclidean(mouth[2], mouth[6])
    vertical_3 = euclidean(mouth[3], mouth[5])
    
    # Calculate the horizontal distance
    horizontal = euclidean(mouth[0], mouth[4])
    
    # Calculate MAR
    mar = (vertical_1 + vertical_2 + vertical_3) / (3.0 * horizontal)
    
    return mar


def send_alert_to_api(alert_type, severity, details):
    """
    Send alert data to external API via POST request.
    
    Args:
        alert_type: Type of alert (e.g., "Drowsiness", "Yawn")
        severity: Severity level ("High" or "Low")
        details: Additional details about the alert
    """
    try:
        # Create JSON payload with ISO 8601 timestamp
        payload = {
            "timestamp": datetime.now().isoformat(),
            "alert_type": alert_type,
            "severity": severity,
            "details": details
        }
        
        # Send POST request
        response = requests.post(API_URL, json=payload, timeout=5)
        response.raise_for_status()
        print(f"Alert sent successfully: {alert_type} - {severity}")
    except requests.exceptions.RequestException as e:
        print(f"Failed to send alert to API: {e}")
    except Exception as e:
        print(f"Unexpected error sending alert: {e}")


def play_alert_sound():
    """
    Play an auditory alert sound when drowsiness is detected.
    Uses simpleaudio to play a sound file if available, or system beep as fallback.
    """
    try:
        if os.path.exists(ALERT_SOUND_PATH) and SIMPLEAUDIO_AVAILABLE:
            # Use simpleaudio if available and sound file exists
            wave_obj = sa.WaveObject.from_wave_file(ALERT_SOUND_PATH)
            play_obj = wave_obj.play()
            play_obj.wait_done()
        else:
            # Fallback to system beep (Windows) - works without any dependencies
            import winsound
            winsound.Beep(1000, 500)  # 1000 Hz for 500 ms
    except Exception as e:
        print(f"Could not play alert sound: {e}")


def main():
    # Initialize video capture
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return
    
    # State variables
    eye_closed_frame_count = 0
    yawn_frame_count = 0
    alert_in_progress = False
    
    print("Drowsiness Detection System Started")
    print("Press 'q' to quit")
    
    while True:
        # Read frame from webcam
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame")
            break
        
        # Convert frame to grayscale for face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces in the grayscale frame
        faces = detector(gray)
        
        # Process each detected face
        for face in faces:
            # Get facial landmarks
            landmarks = predictor(gray, face)
            landmarks = np.array([(p.x, p.y) for p in landmarks.parts()])
            
            # Extract eye and mouth landmarks
            # Left eye: indices 36-42
            left_eye = landmarks[36:42]
            # Right eye: indices 42-48
            right_eye = landmarks[42:48]
            # Mouth: outer points - using indices 48, 51, 54, 57, 60, 63, 66, 67
            # These correspond to the outer mouth landmarks for MAR calculation
            mouth_outer = np.array([
                landmarks[48],  # Left corner
                landmarks[51],  # Top left
                landmarks[54],  # Top center
                landmarks[57],  # Top right
                landmarks[60],  # Right corner
                landmarks[63],  # Bottom right
                landmarks[66],  # Bottom center
                landmarks[67]   # Bottom left
            ])
            
            # All mouth points for visualization (48-68)
            mouth_points = landmarks[48:68]
            
            # Calculate EAR for both eyes and average them
            left_ear = eye_aspect_ratio(left_eye)
            right_ear = eye_aspect_ratio(right_eye)
            ear = (left_ear + right_ear) / 2.0
            
            # Calculate MAR for mouth
            mar = mouth_aspect_ratio(mouth_outer)
            
            # Draw eye and mouth contours for visualization
            left_eye_pts = left_eye.reshape((-1, 1, 2)).astype(np.int32)
            right_eye_pts = right_eye.reshape((-1, 1, 2)).astype(np.int32)
            mouth_pts = mouth_points.reshape((-1, 1, 2)).astype(np.int32)
            
            cv2.polylines(frame, [left_eye_pts], True, (0, 255, 0), 2)
            cv2.polylines(frame, [right_eye_pts], True, (0, 255, 0), 2)
            cv2.polylines(frame, [mouth_pts], True, (255, 0, 0), 2)
            
            # Drowsiness Detection Logic
            if ear < EYE_AR_THRESH:
                eye_closed_frame_count += 1
            else:
                eye_closed_frame_count = 0
                # Reset alert when eyes open again
                if alert_in_progress:
                    alert_in_progress = False
            
            # Trigger drowsiness alert
            if eye_closed_frame_count >= EYE_AR_CONSEC_FRAMES and not alert_in_progress:
                alert_in_progress = True
                send_alert_to_api("Drowsiness", "High", f"Eyes closed for {eye_closed_frame_count} frames (EAR: {ear:.2f})")
                play_alert_sound()
            
            # Yawn Detection Logic
            if mar > MAR_THRESH:
                yawn_frame_count += 1
            else:
                yawn_frame_count = 0
            
            # Trigger yawn alert
            if yawn_frame_count >= MAR_CONSEC_FRAMES:
                send_alert_to_api("Yawn", "Low", f"Mouth open for {yawn_frame_count} frames (MAR: {mar:.2f})")
                yawn_frame_count = 0  # Reset to avoid multiple alerts
            
            # Visual Feedback
            # Display EAR and MAR values
            cv2.putText(frame, f"EAR: {ear:.2f}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(frame, f"MAR: {mar:.2f}", (10, 60),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            # Display alert status
            if alert_in_progress:
                cv2.putText(frame, "ALERT: FATIGUE!", (10, 90),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 3)
        
        # Display the frame
        cv2.imshow("Drowsiness Detection", frame)
        
        # Break loop on 'q' key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print("Drowsiness Detection System Stopped")


if __name__ == "__main__":
    main()

