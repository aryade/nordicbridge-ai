# NordicBridge AI

A relocation companion MVP helping Indian professionals move to Finland with personalized, official-sourced guidance.

## Quick Start

### Prerequisites
- Node.js 18+ & npm
- Python 3.10+
- Git

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env

# Run the server (default: http://localhost:8000)
uvicorn app.main:app --reload
```

**Health check:** `curl http://localhost:8000/health`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Setup environment
cp .env.example .env

# Start dev server (default: http://localhost:5173)
npm run dev
```

### E2E Tests Setup

```bash
cd e2e

# Install dependencies
npm install

# Run Playwright tests
npx playwright test

# Run in headed mode (see browser)
npx playwright test --headed
```

### Backend Tests

```bash
cd backend
source venv/bin/activate

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test
pytest tests/test_health.py -v
```

## Project Structure

```
nordic-bridge-ai/
├── backend/          # FastAPI backend
│   ├── app/
│   │   ├── main.py   # Routes & app
│   │   ├── models.py # Pydantic schemas
│   │   └── config.py # Configuration
│   └── tests/        # Unit tests
├── frontend/         # Vue 3 + TypeScript frontend
│   ├── src/
│   │   ├── components/   # Reusable components
│   │   ├── views/        # Page views
│   │   ├── services/     # API client
│   │   ├── stores/       # Pinia state
│   │   └── App.vue       # Root component
│   └── index.html    # HTML entry point
├── e2e/              # Playwright E2E tests
│   └── tests/
└── README.md         # This file
```

## Development

### Backend Endpoints (Current)
- `GET /health` — Health check
- `GET /` — Welcome message

### Frontend Pages (Current)
- `/` — Welcome page with onboarding form

## Environment Variables

### Backend (`.env`)
```
BACKEND_URL=http://localhost:8000
OPENAI_API_KEY=your_key_here  # Not required for MVP
```

### Frontend (`.env`)
```
VITE_API_URL=http://localhost:8000
```

## Technology Stack

- **Frontend:** Vue 3, TypeScript, Vite, Tailwind CSS, Pinia
- **Backend:** Python, FastAPI, Pydantic
- **Testing:** Pytest (backend), Playwright (E2E)
- **Styling:** Tailwind CSS

## Current Limitations

- No user persistence (stateless MVP)
- No OpenAI integration yet (mock responses only)
- Only "Before arrival" phase in roadmap (post-MVP)
- No user accounts or authentication
- No database (in-memory store only)
- No email/PDF export yet (post-MVP)

## Next Steps

1. Integrate OpenAI API with fallback handling
2. Add questionnaire submission endpoint
3. Implement roadmap generation logic
4. Build task detail views
5. Add export functionality
6. Implement user persistence (optional for MVP)

## Team Notes

See `CLAUDE.md` for development guidelines and architectural decisions.
