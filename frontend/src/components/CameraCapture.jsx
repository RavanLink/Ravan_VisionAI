import React, { useState, useRef, useEffect } from 'react'
import './CameraCapture.css'

function CameraCapture({ onImageCapture, onAnalyze, onReset, loading }) {
  const [isStreaming, setIsStreaming] = useState(false)
  const [capturedImage, setCapturedImage] = useState(null)
  const [error, setError] = useState(null)
  const videoRef = useRef(null)
  const streamRef = useRef(null)

  useEffect(() => {
    return () => {
      stopCamera()
    }
  }, [])

  const startCamera = async () => {
    try {
      setError(null)
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: 'environment' }
      })
      
      if (videoRef.current) {
        videoRef.current.srcObject = stream
        streamRef.current = stream
        setIsStreaming(true)
      }
    } catch (err) {
      setError('Unable to access camera. Please check permissions.')
      console.error('Camera error:', err)
    }
  }

  const stopCamera = () => {
    if (streamRef.current) {
      streamRef.current.getTracks().forEach(track => track.stop())
      streamRef.current = null
      setIsStreaming(false)
    }
  }

  const captureImage = () => {
    if (videoRef.current) {
      const canvas = document.createElement('canvas')
      canvas.width = videoRef.current.videoWidth
      canvas.height = videoRef.current.videoHeight
      const ctx = canvas.getContext('2d')
      ctx.drawImage(videoRef.current, 0, 0)
      
      const imageData = canvas.toDataURL('image/jpeg')
      setCapturedImage(imageData)
      onImageCapture(imageData)
      stopCamera()
    }
  }

  const handleRetake = () => {
    setCapturedImage(null)
    onReset()
    startCamera()
  }

  return (
    <div className="camera-container">
      {error && (
        <div className="camera-error">
          {error}
        </div>
      )}

      {!capturedImage ? (
        <>
          <div className="camera-view">
            {isStreaming ? (
              <video
                ref={videoRef}
                autoPlay
                playsInline
              />
            ) : (
              <div className="camera-placeholder">
                <div className="camera-placeholder-icon">
                  <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M12 15C13.6569 15 15 13.6569 15 12C15 10.3431 13.6569 9 12 9C10.3431 9 9 10.3431 9 12C9 13.6569 10.3431 15 12 15Z" fill="currentColor"/>
                    <path d="M20 5H17.4L15.7 3.29C15.52 3.11 15.26 3 15 3H9C8.74 3 8.48 3.11 8.3 3.29L6.6 5H4C2.9 5 2 5.9 2 7V19C2 20.1 2.9 21 4 21H20C21.1 21 22 20.1 22 19V7C22 5.9 21.1 5 20 5ZM12 18C9.24 18 7 15.76 7 13C7 10.24 9.24 8 12 8C14.76 8 17 10.24 17 13C17 15.76 14.76 18 12 18Z" fill="currentColor" opacity="0.3"/>
                  </svg>
                </div>
                <p className="camera-placeholder-text">
                  Click "Start Camera" to begin
                </p>
              </div>
            )}
          </div>

          <div className="camera-controls">
            {!isStreaming ? (
              <button
                className="btn-camera btn-start"
                onClick={startCamera}
              >
                Start Camera
              </button>
            ) : (
              <>
                <button
                  className="btn-camera btn-capture"
                  onClick={captureImage}
                >
                  Capture Photo
                </button>
                <button
                  className="btn-camera btn-stop"
                  onClick={stopCamera}
                >
                  Stop Camera
                </button>
              </>
            )}
          </div>
        </>
      ) : (
        <>
          <div className="captured-image">
            <img src={capturedImage} alt="Captured" />
          </div>

          <div className="camera-controls">
            <button
              className="btn-camera btn-stop"
              onClick={handleRetake}
              disabled={loading}
            >
              Retake
            </button>
            <button
              className="btn-camera btn-capture"
              onClick={onAnalyze}
              disabled={loading}
            >
              {loading ? (
                <>
                  <span className="spinner"></span>
                  Analyzing...
                </>
              ) : (
                'Analyze Photo'
              )}
            </button>
          </div>
        </>
      )}
    </div>
  )
}

export default CameraCapture
