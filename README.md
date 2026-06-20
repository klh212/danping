# Danping (点评)

A full-stack reviews/ratings application built with Vue 3 (frontend) and Python (backend).

## Project Overview

Danping is a modern web application for managing and browsing reviews/services. The project consists of two main parts:

- **Danping-vue**: Vue 3 + Vite frontend application
- **Danping-py**: Python backend service

## Features

- **Home**: Landing page with overview of services
- **Browse**: Browse and discover available services/reviews
- **Detail**: Detailed view of individual services or reviews
- **Service**: Service management and listing
- **Profile**: User profile management

## Tech Stack

### Frontend
- Vue 3
- Vite
- Vue Router

### Backend
- Python

## Getting Started

### Prerequisites

- Node.js 18+
- Python 3.8+

### Frontend Setup (Danping-vue)

```sh
cd Danping-vue
npm install
```

### Compile and Hot-Reload for Development

```sh
npm run dev
```

### Compile and Minify for Production

```sh
npm run build
```

### Backend Setup (Danping-py)

```sh
cd Danping-py
pip install -r requirements.txt
python main.py
```

## Project Structure

```
Danping/
├── Danping-vue/           # Vue 3 Frontend
│   ├── src/
│   │   ├── api/          # API requests
│   │   ├── assets/       # Static assets & styles
│   │   ├── router/       # Vue Router config
│   │   ├── utils/       # Utility functions
│   │   └── views/       # Page components
│   └── index.html
│
└── Danping-py/           # Python Backend
    └── main.py
```

## Recommended IDE Setup

[VSCode](https://code.visualstudio.com/) + [Volar](https://marketplace.visualstudio.com/items?itemName=Vue.volar) (disable Vetur if installed).

## License

MIT License