import cv2
import requests
import time
import base64
from io import BytesIO

def send_frame(frame):
    """Send a frame to the backend API.
    
    Args:
        frame: OpenCV frame (numpy array)
        
    Returns:
        bool: True if frame was sent successfully, False otherwise
    """
    try:
        # Convert frame to JPEG
        _, buffer = cv2.imencode('.jpg', frame)
        img_bytes = buffer.tobytes()
        
        # Send frame to API with prediction header
        response = requests.post(
            'http://localhost:8000/upload-frame',
            headers={
                'Content-Type': 'application/octet-stream',
                'X-Include-Predictions': 'false'  # Enable predictions
            },
            data=img_bytes,  # Send raw bytes
            timeout=1.0
        )
        
        if response.status_code == 422:
            print(f"Error: Invalid request format. Response: {response.text}")
            return False
        elif response.status_code != 200:
            print(f"Error sending frame: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"Network error sending frame: {e}")
        return False
    except Exception as e:
        print(f"Error processing frame: {e}")
        return False

def main():
    """Main function to capture and send camera frames."""
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return

    print("Starting camera stream...")
    print("Press Ctrl+C to stop")
    
    frame_count = 0
    start_time = time.time()
    last_frame_time = start_time
    
    try:
        while True:
            # Read frame
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame")
                break

            # Calculate FPS
            current_time = time.time()
            frame_count += 1
            if current_time - start_time >= 1.0:
                fps = frame_count / (current_time - start_time)
                print(f"FPS: {fps:.1f}")
                frame_count = 0
                start_time = current_time

            # Control frame rate
            time_since_last_frame = current_time - last_frame_time
            if time_since_last_frame < 0.1:  # 10 FPS
                time.sleep(0.1 - time_since_last_frame)
            
            # Send frame to API with predictions enabled
            if not send_frame(frame):
                print("Failed to send frame, retrying...")
                time.sleep(0.5)  # Wait before retry
                continue
                
            last_frame_time = time.time()

    except KeyboardInterrupt:
        print("\nStopping camera stream...")
    except Exception as e:
        print(f"Unexpected error: {e}")
    finally:
        cap.release()
        print("Camera released")

if __name__ == "__main__":
    main() 