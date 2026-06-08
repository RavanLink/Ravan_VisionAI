# Ravan VisionAI - Frontend

Modern React-based frontend for the Ravan VisionAI computer vision application.

## Features

- 📤 **Image Upload**: Drag and drop or click to upload images
- 📷 **Camera Capture**: Real-time camera access for instant photo capture
- 🎯 **Object Detection**: Analyze images for object detection (ready for backend integration)
- 📊 **Results Display**: Visual representation of detection results with confidence scores
- 🎨 **Modern UI**: Clean, responsive interface with dark theme
- ⚡ **Fast**: Built with Vite for optimal performance

## Tech Stack

- **React 18** - UI library
- **Vite** - Build tool and dev server
- **CSS3** - Custom styling with CSS variables

## Getting Started

### Prerequisites

- Node.js 16+ and npm

### Installation

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The application will open at `http://localhost:3000`

### Build for Production

```bash
npm run build
```

The production build will be in the `dist` folder.

## Project Structure

```
frontend/
├── public/           # Static assets
├── src/
│   ├── components/   # React components
│   │   ├── Header.jsx
│   │   ├── ImageUpload.jsx
│   │   ├── CameraCapture.jsx
│   │   └── ResultsDisplay.jsx
│   ├── App.jsx       # Main app component
│   ├── App.css       # App styles
│   ├── index.css     # Global styles
│   └── main.jsx      # Entry point
├── index.html
├── package.json
└── vite.config.js
```

## Backend Integration

The frontend is ready for backend integration. Update the API call in `src/App.jsx` (line 23-35) to connect to your backend:

```javascript
const response = await fetch('http://your-backend-url/api/analyze', {
  method: 'POST',
  body: formData
})
const data = await response.json()
setResults(data)
```

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build

## Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)

Camera capture requires HTTPS in production environments.
