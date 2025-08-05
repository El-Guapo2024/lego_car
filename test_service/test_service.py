#!/usr/bin/env python3
"""
Simple Stream Viewer for Lego Car Camera API

This script connects to the backend stream endpoint and displays the video stream
in real-time using OpenCV. No frame saving, just pure streaming.
"""

import cv2
import numpy as np
import requests
import threading
import time

class SimpleStreamViewer:
    def __init__(self, backend_url="http://localhost:8000"):
        self.backend_url = backend_url
        self.stream_url = f"{backend_url}/stream"
        self.running = False
        self.current_frame = None
        self.frame_lock = threading.Lock()
        
    def start(self):
        """Start the stream viewer"""
        print(f"Connecting to stream at: {self.stream_url}")
        print("Press 'q' to quit")
        
        self.running = True
        
        # Start stream thread
        stream_thread = threading.Thread(target=self._stream_worker)
        stream_thread.daemon = True
        stream_thread.start()
        
        # Main display loop
        try:
            while self.running:
                with self.frame_lock:
                    if self.current_frame is not None:
                        # Display the frame
                        cv2.imshow('Lego Car Stream', self.current_frame)
                        
                        # Handle key presses
                        key = cv2.waitKey(1) & 0xFF
                        if key == ord('q'):
                            print("Quitting...")
                            break
                            
                time.sleep(0.01)  # Small delay to prevent high CPU usage
                
        except KeyboardInterrupt:
            print("\nInterrupted by user")
        finally:
            self.running = False
            cv2.destroyAllWindows()
    
    def _stream_worker(self):
        """Worker thread that continuously reads from the stream"""
        try:
            response = requests.get(self.stream_url, stream=True)
            response.raise_for_status()
            
            print("Stream connected successfully!")
            
            # Parse multipart stream
            boundary = b'--frame'
            buffer = b''
            
            for chunk in response.iter_content(chunk_size=8192):
                if not self.running:
                    break
                    
                buffer += chunk
                
                # Look for frame boundary
                while boundary in buffer:
                    # Find the start of the frame
                    start_idx = buffer.find(boundary)
                    if start_idx == -1:
                        break
                    
                    # Find the end of the frame (next boundary or end of buffer)
                    end_idx = buffer.find(boundary, start_idx + len(boundary))
                    if end_idx == -1:
                        # Incomplete frame, keep buffering
                        break
                    
                    # Extract the frame data
                    frame_data = buffer[start_idx:end_idx]
                    buffer = buffer[end_idx:]
                    
                    # Parse the frame
                    self._parse_frame(frame_data)
                    
        except requests.exceptions.RequestException as e:
            print(f"Error connecting to stream: {e}")
        except Exception as e:
            print(f"Error in stream worker: {e}")
        finally:
            print("Stream worker stopped")
    
    def _parse_frame(self, frame_data):
        """Parse a single frame from the multipart stream"""
        try:
            # Split the frame data into headers and image data
            parts = frame_data.split(b'\r\n\r\n', 1)
            if len(parts) != 2:
                return
            
            headers, image_data = parts
            
            # Check if it's a JPEG image
            if b'Content-Type: image/jpeg' in headers:
                # Convert bytes to numpy array
                nparr = np.frombuffer(image_data, np.uint8)
                frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
                
                if frame is not None:
                    with self.frame_lock:
                        self.current_frame = frame
                        
        except Exception as e:
            print(f"Error parsing frame: {e}")

def main():
    """Main function"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Simple Lego Car Stream Viewer")
    parser.add_argument("--url", default="http://localhost:8000", 
                       help="Backend URL (default: http://localhost:8000)")
    
    args = parser.parse_args()
    
    viewer = SimpleStreamViewer(args.url)
    viewer.start()

if __name__ == "__main__":
    main() 