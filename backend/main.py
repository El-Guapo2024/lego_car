from fastapi import FastAPI, Header, Response, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from typing import Optional
from classes.stream_handler import StreamHandler
from utils.frame_utils import generate_mock_detection, bytes_to_frame, frame_to_bytes, draw_detection_boxes

app = FastAPI(title="Lego Car Camera API")

# Allow React frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload-frame", response_model=dict)
async def upload_frame(
        frame: bytes = Body(..., media_type="application/octet-stream"),
        include_predictions: Optional[bool] = Header(False, alias="X-Include-Predictions")
) -> JSONResponse:
    """
    Call this endpoing to upload a frame to the backend and append a header 
    X-Include-Predictions to include predictions and draw boxes on the frame.
    
    Args:
        frame: Raw bytes of the frame image (sent in request body)
        include_predictions: Whether to include predictions and draw boxes
    """
    try:
        if not frame:
            raise HTTPException(status_code=400, detail="Empty frame data")
        
        if include_predictions:
            frame_img = bytes_to_frame(frame)

            predictions = generate_mock_detection()

            frame_with_boxes = draw_detection_boxes(frame_img, predictions)

            frame_bytes = frame_to_bytes(frame_with_boxes)

            frame = frame_bytes
        
        StreamHandler.process_frame(frame)
        return JSONResponse(content={"status": "frame_received"})

    except HTTPException as e:
        raise
    except Exception as e:
        print(f"Unexpected error in upload_frame: {e}")
        raise HTTPException(status_code=500, detail=f"Server error: {str(e)}")
    
@app.get("/stream")
async def stream() -> Response:
    """Get the video stream.
    
    Returns:
        Streaming response with video frames
    """
    print("We got the response44 ")
    try:
        print("Streaming...")
        stream = StreamHandler.get_stream()
        if stream is None:
            raise HTTPException(status_code=404, detail="No stream available")
        
        return StreamingResponse( stream, media_type="multipart/x-mixed-replace; boundary=frame")
    except Exception as e:
        print(f"Error in stream: {e}")
        raise HTTPException(status_code=500, detail=f"Server error: {str(e)}")