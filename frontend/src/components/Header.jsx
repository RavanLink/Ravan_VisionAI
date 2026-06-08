import React from 'react'
import './Header.css'

function Header() {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo">
          <div className="logo-icon">
            <svg viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
              {/* Outer circle with gradient */}
              <circle cx="20" cy="20" r="18" stroke="url(#gradient1)" strokeWidth="2" fill="none"/>
              
              {/* Eye symbol representing vision */}
              <path d="M20 12C14 12 9.27 15.61 7 20C9.27 24.39 14 28 20 28C26 28 30.73 24.39 33 20C30.73 15.61 26 12 20 12Z" fill="url(#gradient2)"/>
              
              {/* Iris */}
              <circle cx="20" cy="20" r="5" fill="url(#gradient3)"/>
              
              {/* Pupil */}
              <circle cx="20" cy="20" r="2.5" fill="#1a1a2e"/>
              
              {/* Light reflection */}
              <circle cx="21.5" cy="18.5" r="1" fill="white" opacity="0.8"/>
              
              {/* AI neural network nodes */}
              <circle cx="12" cy="10" r="1.5" fill="#6366f1" opacity="0.6"/>
              <circle cx="28" cy="10" r="1.5" fill="#6366f1" opacity="0.6"/>
              <circle cx="10" cy="20" r="1.5" fill="#8b5cf6" opacity="0.6"/>
              <circle cx="30" cy="20" r="1.5" fill="#8b5cf6" opacity="0.6"/>
              
              {/* Connecting lines */}
              <line x1="12" y1="10" x2="15" y2="15" stroke="#6366f1" strokeWidth="0.5" opacity="0.4"/>
              <line x1="28" y1="10" x2="25" y2="15" stroke="#6366f1" strokeWidth="0.5" opacity="0.4"/>
              
              {/* Gradients */}
              <defs>
                <linearGradient id="gradient1" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" style={{stopColor:'#6366f1', stopOpacity:1}} />
                  <stop offset="100%" style={{stopColor:'#8b5cf6', stopOpacity:1}} />
                </linearGradient>
                <linearGradient id="gradient2" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" style={{stopColor:'#6366f1', stopOpacity:0.8}} />
                  <stop offset="100%" style={{stopColor:'#8b5cf6', stopOpacity:0.8}} />
                </linearGradient>
                <linearGradient id="gradient3" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" style={{stopColor:'#818cf8', stopOpacity:1}} />
                  <stop offset="100%" style={{stopColor:'#a78bfa', stopOpacity:1}} />
                </linearGradient>
              </defs>
            </svg>
          </div>
          <span className="logo-text">Ravan VisionAI</span>
        </div>
        <nav className="nav">
          <span className="status-badge">Powered by AI</span>
        </nav>
      </div>
    </header>
  )
}

export default Header
