# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

This is a Baseball Player List application with React frontend and Flask backend. The project displays historical baseball players with their statistics, allows sorting by hits or home runs, generates AI descriptions, and enables player data editing. 

**Key Features:**
- Fetches data from external baseball API (https://api.hirefraction.com/api/test/baseball)
- Sortable player list by hits or home runs
- LLM-generated player descriptions
- Edit player data functionality
- Material-UI frontend with Flask REST API backend

## Development Commands

### Frontend (React App)
The main application is located in `frontend/nbaplayerslist/` and uses Create React App with React Scripts 5.0.1.

```bash
# Navigate to the frontend directory
cd frontend/nbaplayerslist

# Install dependencies
npm install

# Start development server (runs on http://localhost:3000)
npm start

# Run tests in watch mode
npm test

# Run a specific test file
npm test -- PlayerComponent.test.js

# Run tests without watch mode
npm test -- --watchAll=false

# Build for production
npm run build

# Lint and format (if configured)
npm run lint
```

### Common Development Workflow
```bash
# Start development
cd frontend/nbaplayerslist && npm start

# Run tests in another terminal
cd frontend/nbaplayerslist && npm test
```

### Backend (Flask API)
The backend is located in `backend/` and provides REST API endpoints for baseball player data.

```bash
# Navigate to backend directory
cd backend

# Activate virtual environment
source venv/bin/activate

# Install dependencies (first time only)
pip install -r requirements.txt

# Run development server (default: http://127.0.0.1:5000)
python run.py

# Alternative: Run with Flask directly
FLASK_APP=main.py flask run

# Test API endpoints
curl http://127.0.0.1:5000/health
curl "http://127.0.0.1:5000/api/players?sort_by=hits&order=desc"
curl http://127.0.0.1:5000/api/players/1
```

## Architecture and Structure

### Technology Stack
- **Frontend Framework**: React 19.1.1
- **UI Library**: Material-UI (MUI) 7.3.2 with @emotion for styling
- **Build Tool**: Create React App (react-scripts 5.0.1)
- **Testing**: Jest with React Testing Library
- **State Management**: Built-in React hooks (no external state management currently)

### Project Structure
```
nbaplayer/
├── frontend/
│   └── nbaplayerslist/          # React application
│       ├── public/              # Static assets and HTML template
│       ├── src/                 # Source code
│       │   ├── App.js           # Main app component
│       │   ├── index.js         # Application entry point
│       │   └── App.css          # Main styles
│       ├── package.json         # Dependencies and scripts
│       └── node_modules/        # Dependencies
├── backend/                     # Flask API server
│   ├── app/                     # Application modules
│   │   ├── api/                 # API blueprints
│   │   │   ├── players.py       # Player endpoints
│   │   │   └── teams.py         # Team/position endpoints
│   │   ├── models/              # Data models
│   │   │   └── player.py        # BaseballPlayer model
│   │   └── utils/               # Utilities
│   │       └── llm.py           # LLM integration
│   ├── venv/                    # Python virtual environment
│   ├── main.py                  # Flask application factory
│   ├── run.py                   # Development server runner
│   ├── requirements.txt         # Python dependencies
│   └── .env                     # Environment variables
└── .git/                        # Git repository
```

### Current State
The application is in early development phase:
- Uses default Create React App template
- No custom NBA player components yet
- Ready for Material-UI integration
- Standard React 19 setup with modern features

### Key Dependencies
- **@mui/material**: Core Material-UI components
- **@mui/icons-material**: Material-UI icons
- **@emotion/react** & **@emotion/styled**: CSS-in-JS styling
- **@testing-library/react**: React component testing utilities
- **react** & **react-dom**: React 19.1.1 core libraries

## Development Guidelines

### Component Architecture
When building baseball player components, follow these patterns:
- Use functional components with hooks
- Implement Material-UI components for consistent styling
- Structure components in logical directories (e.g., `src/components/Players/`)
- Connect to Flask API backend for data operations
- Handle player editing and LLM description generation

### Data Management
- Baseball player data follows the BaseballPlayer model (hits, home runs, position, etc.)
- Frontend communicates with Flask API at http://127.0.0.1:5000
- Implement sorting by hits or home runs
- Handle player editing through PUT requests
- Display LLM-generated descriptions from GET /api/players/<id>

### Testing Strategy
- Write unit tests for individual components
- Use React Testing Library for component testing
- Test NBA player data rendering and interactions
- Mock API calls for player data

### Development Best Practices
- The project uses React 19's latest features
- Material-UI theming should be configured for consistent NBA branding
- Implement responsive design for mobile and desktop
- Consider accessibility standards for sports data presentation

## File Locations

### Key Configuration Files
- `frontend/nbaplayerslist/package.json` - Dependencies and scripts
- `frontend/nbaplayerslist/public/index.html` - HTML template
- `frontend/nbaplayerslist/src/index.js` - App entry point

### Development Files
- `frontend/nbaplayerslist/src/App.js` - Main application component
- `frontend/nbaplayerslist/src/App.test.js` - Main app tests

## Future Architecture Considerations

### Current Features
- Baseball player listing from external API
- Sorting by hits or home runs (ascending/descending)
- Individual player detail views with LLM descriptions
- Player data editing functionality
- Flask REST API backend with CORS support

### Potential Enhancements
- Real LLM API integration (OpenAI, Anthropic)
- Player image display
- Advanced statistics and analytics
- Database persistence for edited player data
- User authentication and favorites

### Scalability Patterns
- Migrate from in-memory storage to proper database (PostgreSQL, MongoDB)
- Implement caching for external API calls
- Add proper error handling and retry logic
- Consider state management library for complex frontend state
- Implement proper logging and monitoring
