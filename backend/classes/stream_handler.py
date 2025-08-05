import asyncio
from typing import AsyncGenerator, Optional

class StreamHandler:
    _camera_buffer: Optional[bytes] = None  # Class variable to store the latest frame
    _last_frame_time: float = 0.0  # Track last frame time for FPS control
    
    @classmethod
    async def get_stream(cls) -> AsyncGenerator[bytes, None]:
        """Generate video stream from the camera buffer.
        
        Yields:
            Frame bytes from the camera buffer in MJPEG format
        """
        print("Starting stream generator...")
        while True:
            try:
                if cls._camera_buffer is None:
                    print("Waiting for first frame...")
                    await asyncio.sleep(0.1)  # Prevent CPU overuse
                    continue
                
                # Control frame rate
                current_time = asyncio.get_event_loop().time()
                time_since_last_frame = current_time - cls._last_frame_time
                if time_since_last_frame < 0.033:  # ~30 FPS
                    await asyncio.sleep(0.033 - time_since_last_frame)
                
                # Format frame as MJPEG
                frame_data = (
                    b'--frame\r\n'
                    b'Content-Type: image/jpeg\r\n'
                    b'Content-Length: ' + str(len(cls._camera_buffer)).encode() + b'\r\n\r\n' +
                    cls._camera_buffer + b'\r\n'
                )
                
                print(f"Sending frame, size: {len(frame_data)} bytes")
                
                # Yield the frame
                yield frame_data
                cls._last_frame_time = asyncio.get_event_loop().time()
                
            except Exception as e:
                print(f"Error in stream: {e}")
                await asyncio.sleep(1)  # Wait before retrying
    
    @classmethod
    def process_frame(cls, frame_bytes: bytes) -> None:
        """Process an uploaded frame and update the camera buffer.
        
        Args:
            frame_bytes: Raw bytes of the frame image
            
        Raises:
            TypeError: If frame_bytes is not bytes
            ValueError: If frame_bytes is empty
        """
        if not isinstance(frame_bytes, bytes):
            raise TypeError("frame_bytes must be bytes")
        
        try:
            print(f"Processing new frame, size: {len(frame_bytes)} bytes")
            cls._camera_buffer = frame_bytes
        except Exception as e:
            print(f"Error processing frame: {e}")
            raise e