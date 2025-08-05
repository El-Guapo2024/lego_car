import cv2
import numpy as np
import random
from typing import List, Dict, Any, Optional, Tuple

def bytes_to_frame(img_bytes: bytes) -> Optional[np.ndarray]:
    """Convert bytes to OpenCV frame.
    
    Args:
        img_bytes: Raw bytes of the image
        
    Returns:
        OpenCV frame as numpy array or None if conversion fails
    """
    try:
        nparr = np.frombuffer(img_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if frame is None:
            return None
        return frame
    except Exception as e:
        print(f"Error converting bytes to frame: {e}")
        return None

def frame_to_bytes(frame: np.ndarray) -> Optional[bytes]:
    """Convert OpenCV frame to bytes.
    
    Args:
        frame: OpenCV frame as numpy array
        
    Returns:
        Frame as bytes or None if conversion fails
    """
    try:
        if not isinstance(frame, np.ndarray):
            raise TypeError("frame must be a numpy array")
        _, buffer = cv2.imencode('.jpg', frame)
        return buffer.tobytes()
    except Exception as e:
        print(f"Error converting frame to bytes: {e}")
        return None

def generate_mock_detection() -> List[Dict[str, Any]]:
    """Generate mock object detection results.
    
    Returns:
        List of detection dictionaries with 'bbox', 'class', and 'confidence'
    """
    # Generate random box coordinates
    x = random.randint(10, 400)
    y = random.randint(10, 300)
    w = random.randint(50, 150)
    h = random.randint(50, 150)
    
    # Generate random class and confidence
    classes = ['car', 'person']
    class_name = random.choice(classes)
    confidence = round(random.uniform(0.5, 1.0), 2)
    
    return [{
        'class': class_name,
        'confidence': confidence,
        'bbox': [x, y, w, h]  # [x, y, width, height]
    }]

def draw_detection_boxes(frame: np.ndarray, detections: List[Dict[str, Any]]) -> Optional[np.ndarray]:
    """Draw detection boxes on the frame.
    
    Args:
        frame: OpenCV frame (numpy array)
        detections: List of detection dictionaries with 'bbox', 'class', and 'confidence'
    
    Returns:
        Frame with detection boxes drawn or None if drawing fails
    """
    try:
        if not isinstance(frame, np.ndarray):
            raise TypeError("frame must be a numpy array")
            
        # Create a copy of the frame to avoid modifying the original
        frame_copy = frame.copy()
        
        # Colors for different classes (BGR format)
        colors = {
            'car': (0, 255, 0),    # Green
            'person': (0, 0, 255),  # Red
            'default': (255, 0, 0)  # Blue
        }
        
        for det in detections:
            try:
                # Validate detection format
                if not all(k in det for k in ['bbox', 'class', 'confidence']):
                    print(f"Invalid detection format: {det}")
                    continue
                    
                # Get box coordinates
                x, y, w, h = det['bbox']
                
                # Validate coordinates
                if not all(isinstance(v, (int, float)) for v in [x, y, w, h]):
                    print(f"Invalid box coordinates: {det['bbox']}")
                    continue
                
                # Get color for this class
                color = colors.get(det['class'], colors['default'])
                
                # Draw rectangle
                cv2.rectangle(frame_copy, (x, y), (x + w, y + h), color, 2)
                
                # Prepare label text
                label = f"{det['class']}: {det['confidence']:.2f}"
                
                # Get text size
                (text_width, text_height), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)
                
                # Draw label background
                cv2.rectangle(frame_copy, (x, y - text_height - 10), (x + text_width, y), color, -1)
                
                # Draw label text
                cv2.putText(frame_copy, label, (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
            except Exception as e:
                print(f"Error drawing detection box: {e}")
                continue
        
        return frame_copy
    except Exception as e:
        print(f"Error in draw_detection_boxes: {e}")
        return None 