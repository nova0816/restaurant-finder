# Restaurant Finder

An AI-powered restaurant search application that helps users find the perfect restaurant by location and natural language preferences.

## Overview

This application consists of two main components:
1. **Frontend** - Next.js web application with a clean, responsive UI ✅
2. **Backend** - FastAPI service that handles AI parsing and Google Places API integration ✅

## Architecture

```
┌──────────────────────────────────────────────┐
│           User Browser                       │
│     (Next.js Frontend - Port 3000)           │
└──────────────┬───────────────────────────────┘
               │ HTTP/REST API
               ▼
┌──────────────────────────────────────────────┐
│       FastAPI Backend (Port 8000)            │
│  ┌──────────────────────────────────────┐   │
│  │  AI Parser (Claude/OpenAI)           │   │
│  │  - Extract cuisine, price, prefs     │   │
│  └──────────────────────────────────────┘   │
│  ┌──────────────────────────────────────┐   │
│  │  Google APIs Integration             │   │
│  │  - Geocoding API (location → coords) │   │
│  │  - Places API (search restaurants)   │   │
│  └──────────────────────────────────────┘   │
│  ┌──────────────────────────────────────┐   │
│  │  AI Ranker (Optional)                │   │
│  │  - Score & explain matches           │   │
│  └──────────────────────────────────────┘   │
└──────────────────────────────────────────────┘
```

## Features

- **Dual Input Interface**: Separate fields for location and preferences
- **AI Natural Language Processing**: Understands complex preferences like "spicy Thai food, budget-friendly, good for groups"
- **Google Places Integration**: Real restaurant data with ratings, reviews, and photos
- **Geolocation Support**: One-click location detection
- **Responsive Design**: Works on all devices
- **AI Explanations**: Shows why each restaurant matches your preferences

## Tech Stack

### Frontend
- Next.js 14+ (React, TypeScript)
- Tailwind CSS
- Geolocation API

### Backend
- FastAPI (Python)
- Anthropic Claude API or OpenAI API
- Google Geocoding API
- Google Places API
- Pydantic for validation
- Uvicorn ASGI server

## Project Structure

```
restaurant-finder/
├── README.md                    # Project overview
│
├── frontend/                    # Next.js application
│   ├── app/
│   │   ├── page.tsx            # Main search page
│   │   ├── layout.tsx          # Root layout
│   │   └── globals.css         # Global styles
│   ├── components/
│   │   ├── SearchForm.tsx      # Two-input search form
│   │   ├── RestaurantCard.tsx  # Restaurant display
│   │   └── ResultsDisplay.tsx  # Results list
│   ├── lib/
│   │   └── api.ts              # API client
│   ├── types/
│   │   └── index.ts            # TypeScript types
│   ├── package.json
│   └── README.md
│
└── backend/                     # FastAPI application
    ├── src/
    │   ├── main.py             # FastAPI entry point
    │   ├── config.py           # Settings
    │   ├── api/
    │   │   └── routes.py       # API endpoints
    │   ├── services/
    │   │   ├── ai_parser.py    # AI preference parsing
    │   │   ├── geocoding.py    # Location to coords
    │   │   └── places_search.py # Google Places search
    │   └── models/
    │       └── schemas.py      # Pydantic models
    ├── tests/
    ├── requirements.txt
    ├── .env.example
    ├── run.py
    └── README.md
```

## Getting Started

### Frontend Setup

```bash
cd frontend
npm install
cp .env.local.example .env.local
npm run dev
```

The frontend will be available at http://localhost:3000

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
python run.py
```

The backend will be available at http://localhost:8000
- API Docs: http://localhost:8000/docs

**Required API Keys:**
1. Google Cloud Platform APIs (Geocoding + Places)
2. Anthropic Claude API or OpenAI API

See `backend/README.md` for detailed setup instructions.

## Required API Keys

You'll need to obtain:

1. **Google Cloud Platform**
   - Create project at https://console.cloud.google.com
   - Enable Geocoding API
   - Enable Places API
   - Create API key with restrictions

2. **AI Provider**
   - Anthropic Claude API: https://console.anthropic.com (recommended)
   - OR OpenAI API: https://platform.openai.com

## API Endpoint Specification

### POST /api/search

Search for restaurants based on location and preferences.

**Request Body:**
```json
{
  "location": "Times Square, NYC",
  "preferences": "Spicy Thai food, budget-friendly, good for groups"
}
```

**Response:**
```json
{
  "restaurants": [
    {
      "id": "ChIJxxx...",
      "name": "Amazing Thai Restaurant",
      "rating": 4.5,
      "userRatingsTotal": 1234,
      "priceLevel": 2,
      "address": "123 Main St, New York, NY",
      "distance": 0.5,
      "photoUrl": "https://...",
      "isOpen": true,
      "aiExplanation": "This restaurant serves authentic spicy Thai dishes at affordable prices...",
      "googleMapsUrl": "https://maps.google.com/?cid=..."
    }
  ],
  "message": "Found 5 restaurants matching your preferences"
}
```

## Status

1. ✅ Frontend UI built
2. ✅ FastAPI backend built
3. ✅ Google APIs integrated (Geocoding + Places)
4. ✅ AI parsing service (Claude/OpenAI)
5. ✅ Ranking algorithm with AI explanations
6. ⏳ Optional features (map view, advanced filters, caching, etc.)

## Deployment

### Frontend
- Deploy to Vercel (recommended)
- Or any Node.js hosting platform

### Backend
- Deploy to AWS, Google Cloud, or DigitalOcean
- Use Docker for containerization
- Set up Nginx as reverse proxy

## Environment Variables

### Frontend
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Backend (when implemented)
```
GOOGLE_MAPS_API_KEY=your_google_api_key
ANTHROPIC_API_KEY=your_anthropic_key
```

## License

MIT
