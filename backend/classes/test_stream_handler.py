import pytest 
import cv2
import numpy as np

from backend.classes.stream_handler import StreamHandler
from backend.utils.frame_utils import frame_to_bytes

class TestStreamHandler:

    @pytest.mark.asyncio
    async def test_get_stream(self):
        """Test the stream generator."""

        image_path = "/Users/juanantonioluera/ws/lego_car/backend/classes/test_data/chaotic-room.jpeg"

        test_frame = cv2.imread(image_path)



        frame_bytes = frame_to_bytes(test_frame)

        StreamHandler.process_frame(frame_bytes)

        stream_generator = StreamHandler.get_stream()

        frame = await stream_generator.__anext__()

        # Extract the raw JPEG data from the MJPEG frame
        start_index = frame.find(b"\r\n\r\n") + 4  # Locate the start of JPEG data
        jpeg_data = frame[start_index:]

        # Decode the JPEG data back into an image
        decoded_frame = cv2.imdecode(np.frombuffer(jpeg_data, np.uint8), cv2.IMREAD_COLOR)

        # Display the frame using OpenCV
        if decoded_frame is not None:
            cv2.imshow("Streamed Frame", decoded_frame)
            cv2.waitKey(0)  # Wait for a key press to close the window
            cv2.destroyAllWindows()
        else:
            print("Failed to decode the streamed frame.")


