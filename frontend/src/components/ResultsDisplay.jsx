import React from 'react'
import './ResultsDisplay.css'

function ResultsDisplay({ results, image }) {
  if (!results) return null

  return (
    <div className="results-container">
      <div className="results-header">
        <div className="results-icon">
          <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M9 16.17L4.83 12L3.41 13.41L9 19L21 7L19.59 5.59L9 16.17Z" fill="currentColor"/>
          </svg>
        </div>
        <h2 className="results-title">Analysis Results</h2>
      </div>

      <div className="results-grid">
        <div className="results-section">
          <h3 className="section-title">Detected Objects</h3>
          {results.detections && results.detections.length > 0 ? (
            <div className="detections-list">
              {results.detections.map((detection, index) => (
                <div key={index} className="detection-item">
                  <span className="detection-label">{detection.label}</span>
                  <div className="detection-confidence">
                    <div className="confidence-bar">
                      <div
                        className="confidence-fill"
                        style={{ width: `${detection.confidence * 100}%` }}
                      ></div>
                    </div>
                    <span className="confidence-text">
                      {(detection.confidence * 100).toFixed(1)}%
                    </span>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="no-detections">No objects detected</div>
          )}

          <h3 className="section-title" style={{ marginTop: '1.5rem' }}>
            Metadata
          </h3>
          <div className="meta-info">
            <div className="meta-item">
              <span className="meta-label">Processing Time</span>
              <span className="meta-value">{results.processingTime}</span>
            </div>
            <div className="meta-item">
              <span className="meta-label">Image Size</span>
              <span className="meta-value">{results.imageSize}</span>
            </div>
            <div className="meta-item">
              <span className="meta-label">Objects Found</span>
              <span className="meta-value">
                {results.detections ? results.detections.length : 0}
              </span>
            </div>
          </div>
        </div>

        <div className="results-section">
          <h3 className="section-title">Analyzed Image</h3>
          <div className="image-with-detections">
            <img src={image} alt="Analyzed" />
          </div>
        </div>
      </div>
    </div>
  )
}

export default ResultsDisplay
