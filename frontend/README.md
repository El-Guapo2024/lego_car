# Lego Car Frontend

This is the frontend application for the Lego Car project. It provides a web interface to view the camera stream from the car.

## Setup

1. Make sure you have Node.js installed (version 16 or higher recommended)
2. Install dependencies:
   ```bash
   cd frontend
   npm install
   ```

## Development

To run the development server:

```bash
npm run dev
```

The application will be available at `http://localhost:5173`

Make sure the backend server is running at `http://localhost:8000` for the video stream to work.

## Building for Production

To create a production build:

```bash
npm run build
```

The built files will be in the `dist` directory.

## Features

- Real-time video stream from the Lego Car camera
- Start/Stop stream controls
- Responsive design that works on desktop and mobile
- Modern UI with smooth animations 