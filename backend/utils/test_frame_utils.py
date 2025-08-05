import pytest 
import cv2
import numpy as np 
import random
from unittest.mock import patch, MagicMock
from utils.frame_utils import (
    bytes_to_frame,
    frame_to_bytes,
    draw_detection_boxes,
    generate_mock_detection,
)


class TestFrameUtils:
    
    def test_bytes_to_frame(self):

        image_path = "/Users/juanantonioluera/ws/lego_car/backend/utils/test_data/chaotic-room.jpeg"

        original_frame = cv2.imread(image_path)

        if original_frame is None:
            print(f"Failed to load image from {image_path}")
            assert False, "Failed to load image"
        
        print(f" Image loaded successfully from {image_path}")
        print(f"Image shape: {original_frame.shape}")
        print(f" Size: {original_frame.size} pixels")

        # Met

        # Convert frame to bytes
        frame_bytes = frame_to_bytes(original_frame)
        frame_from_bytes = bytes_to_frame(frame_bytes)

        if frame_from_bytes is not None:
            assert original_frame.shape == frame_from_bytes.shape
            assert original_frame.size == frame_from_bytes.size
            assert original_frame.dtype == frame_from_bytes.dtype
        else:
            assert False, "Failed to convert bytes back to frame"
        
        cv2.imwrite("/Users/juanantonioluera/ws/lego_car/backend/utils/test_data/resulting_frame.jpg", frame_from_bytes)

    def test_generate_mock_detection(self):
        detection = generate_mock_detection()
        assert detection["class"] is not None
        assert detection["confidence"] is not None
        assert len(detection["bbox"].dimensions) == 3  # Assuming bbox.dimensions is a list of 3 elements

    def test_draw_detection_box(self):

        image_path = "/Users/juanantonioluera/ws/lego_car/backend/utils/test_data/chaotic-room.jpeg"

        original_frame = cv2.imread(image_path)

        detection = generate_mock_detection()

        new_frame = draw_detection_boxes(original_frame, detection)

        cv2.imwrite("/Users/juanantonioluera/ws/lego_car/backend/utils/test_data/resulting_frame_with_detection.jpg", new_frame)

     