import pytest
import cv2
from fastapi.testclient import TestClient
import numpy as np
import time

from backend.utils.frame_utils import frame_to_bytes
from main import app

client = TestClient(app)

class TestMain:
    def test_upload_and_stream(self):
        """Test the workflow of uploading a frame and streaming it."""

        # Path to the test image
        image_path = "/Users/juanantonioluera/ws/lego_car/backend/classes/test_data/chaotic-room.jpeg"
        test_frame = cv2.imread(image_path)
        assert test_frame is not None, f"Image not found at {image_path}"

        # Convert the frame to bytes
        frame_bytes = frame_to_bytes(test_frame)

        # Step 1: Upload the frame using POST
        upload_response = client.post(
            "/upload-frame",
            headers={"Content-Type": "application/octet-stream"},
            data=frame_bytes
        )
        assert upload_response.status_code == 200
        assert upload_response.json() == {"status": "frame_received"}

        # Step 2: Retrieve the stream using GET
        with client.stream("GET", "/stream") as stream_response:
            assert stream_response.status_code == 200
            assert stream_response.headers["Content-Type"] == "multipart/x-mixed-replace; boundary=frame"

            start_time = time.time()
            frame_count = 0
            bytes_data = b""

            # Read the first frame from the stream
            for chunk in stream_response.iter_content(chunk_size=1024):
                bytes_data += chunk
                a = bytes_data.find(b'\xff\xd8')
                b = bytes_data.find(b'\xff\xd9')

                if a != -1 and b != -1:
                    jpg = bytes_data[a:b+2]
                    bytes_data = bytes_data[b+2]
                    decoded_frame = cv2.imdecode(np.frombuffer(jpg, np.uint8), cv2.IMREAD_COLOR)

                    if decoded_frame is not None:
                        cv2.imshow('Stream', decoded_frame)
                        frame_count += 1
                        if cv2.waitKey(1) == 27 :
                            break
                    
                    if time.time() - start_time > 10:
                        break 
            cv2.destroyAllWindows()
            print(f"Streamed and displayed {frame_count} frames in 10 seconds.")