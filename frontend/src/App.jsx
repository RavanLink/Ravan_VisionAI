import React, { useState } from 'react'
import './App.css'
import Header from './components/Header'
import ImageUpload from './components/ImageUpload'
import CameraCapture from './components/CameraCapture'
import ResultsDisplay from './components/ResultsDisplay'

function App() {
  const [activeTab, setActiveTab] = useState('upload')
  const [image, setImage] = useState(null)
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleImageSelect = (selectedImage) => {
    setImage(selectedImage)
    setResults(null)
    setError(null)
  }

  const handleAnalyze = async () => {
    if (!image) return

    setLoading(true)
    setError(null)

    try {
      // TODO: Replace with actual API call to backend
      // Simulating API call with mock data
      await new Promise(resolve => setTimeout(resolve, 2000))
      
      const mockResults = {
        detections: [
          { label: 'Person', confidence: 0.95, bbox: [100, 100, 200, 300] },
          { label: 'Car', confidence: 0.88, bbox: [300, 150, 450, 280] },
          { label: 'Dog', confidence: 0.76, bbox: [500, 200, 600, 350] }
        ],
        processingTime: '1.2s',
        imageSize: '1920x1080'
      }

      setResults(mockResults)
    } catch (err) {
      setError('Failed to analyze image. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const handleReset = () => {
    setImage(null)
    setResults(null)
    setError(null)
  }

  return (
    <div className="app">
      <Header />
      
      <main className="main-content">
        <div className="container">
          <div className="tab-switcher">
            <button
              className={`tab-button ${activeTab === 'upload' ? 'active' : ''}`}
              onClick={() => setActiveTab('upload')}
            >
              Upload Image
            </button>
            <button
              className={`tab-button ${activeTab === 'camera' ? 'active' : ''}`}
              onClick={() => setActiveTab('camera')}
            >
              Camera Capture
            </button>
          </div>

          <div className="content-area">
            {activeTab === 'upload' ? (
              <ImageUpload
                image={image}
                onImageSelect={handleImageSelect}
                onAnalyze={handleAnalyze}
                onReset={handleReset}
                loading={loading}
              />
            ) : (
              <CameraCapture
                onImageCapture={handleImageSelect}
                onAnalyze={handleAnalyze}
                onReset={handleReset}
                loading={loading}
              />
            )}

            {error && (
              <div className="error-message">
                {error}
              </div>
            )}

            {results && (
              <ResultsDisplay results={results} image={image} />
            )}
          </div>
        </div>
      </main>
    </div>
  )
}

export default App
