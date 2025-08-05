import { useState, useRef, useEffect } from 'react'
import './App.css'

function App() {
    const [isStreaming, setIsStreaming] = useState(false)
    const videoRef = useRef(null)
    const readerRef = useRef(null)

    // Get the correct backend URL based on current location
    const getBackendUrl = () => {
        // If accessing from external device, use the host's IP
        const hostname = window.location.hostname
        if (hostname !== 'localhost' && hostname !== '127.0.0.1') {
            // We're on an external device, use the same hostname but port 8000
            return `http://${hostname}:8000`
        }
        // Local development
        return 'http://localhost:8000'
    }

    // Start streaming automatically
    useEffect(() => {
        startStream()
        
        // Cleanup on unmount
        return () => {
            if (readerRef.current) {
                readerRef.current.cancel()
            }
        }
    }, [])

    const startStream = async () => {
        try {
            const backendUrl = getBackendUrl()
            console.log("Starting stream...")
            console.log(`Backend URL: ${backendUrl}`)
            setIsStreaming(false)
            
            const response = await fetch(`${backendUrl}/stream`)
            
            if (!response.ok) {
                throw new Error(`Stream failed: ${response.status}`)
            }
            
            console.log("Stream connected successfully!")
            const reader = response.body.getReader()
            readerRef.current = reader
            setIsStreaming(true)

            // Parse multipart stream
            const boundary = '--frame'
            let buffer = new Uint8Array(0)
            
            while (true) {
                const { value, done } = await reader.read()
                
                if (done) {
                    setIsStreaming(false)
                    break
                }

                // Append new chunk to buffer
                const newBuffer = new Uint8Array(buffer.length + value.length)
                newBuffer.set(buffer)
                newBuffer.set(value, buffer.length)
                buffer = newBuffer
                
                // Look for frame boundaries
                const boundaryBytes = new TextEncoder().encode(boundary)
                let startIdx = findBytes(buffer, boundaryBytes)
                
                while (startIdx !== -1) {
                    const endIdx = findBytes(buffer, boundaryBytes, startIdx + boundaryBytes.length)
                    
                    if (endIdx === -1) {
                        // Incomplete frame, keep buffering
                        break
                    }
                    
                    // Extract frame data
                    const frameData = buffer.slice(startIdx, endIdx)
                    buffer = buffer.slice(endIdx)
                    
                    // Parse the frame
                    await parseFrame(frameData)
                    
                    // Look for next boundary
                    startIdx = findBytes(buffer, boundaryBytes)
                }
            }
            
        } catch (error) {
            console.error('Stream error:', error)
            setIsStreaming(false)
        }
    }

    const findBytes = (array, searchBytes, startIndex = 0) => {
        for (let i = startIndex; i <= array.length - searchBytes.length; i++) {
            let found = true
            for (let j = 0; j < searchBytes.length; j++) {
                if (array[i + j] !== searchBytes[j]) {
                    found = false
                    break
                }
            }
            if (found) return i
        }
        return -1
    }

    const parseFrame = async (frameData) => {
        try {
            // Convert to string to find headers
            const frameText = new TextDecoder().decode(frameData)
            const headerEnd = frameText.indexOf('\r\n\r\n')
            
            if (headerEnd === -1) return
            
            const headers = frameText.substring(0, headerEnd)
            
            // Check if it's a JPEG image
            if (headers.includes('Content-Type: image/jpeg')) {
                // Extract image data (skip headers)
                const imageStart = headerEnd + 4
                const imageData = frameData.slice(imageStart)
                
                // Create blob from image data
                const blob = new Blob([imageData], { type: 'image/jpeg' })
                const url = URL.createObjectURL(blob)
                
                if (videoRef.current) {
                    // Clean up old URL
                    if (videoRef.current.src) {
                        URL.revokeObjectURL(videoRef.current.src)
                    }
                    videoRef.current.src = url
                }
            }
        } catch (error) {
            console.error('Error parsing frame:', error)
        }
    }

    return (
        <div className="App">
            <div className="video-container">
                {isStreaming ? (
                    <img 
                        ref={videoRef}
                        alt="Camera Stream"
                        className="stream-video"
                    />
                ) : (
                    <div className="no-stream">
                        <h2>NO STREAM</h2>
                        <p>Connecting to: {getBackendUrl()}</p>
                    </div>
                )}
            </div>
        </div>
    )
}

export default App