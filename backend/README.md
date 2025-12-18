# Restaurant Finder - Backend API

FastAPI backend service for AI-powered restaurant search using Google Places API and Claude/OpenAI.

## Features

- **AI Natural Language Processing**: Parse user preferences using Claude or OpenAI
- **Google Places Integration**: Search restaurants with ratings, reviews, photos
- **Smart Geocoding**: Convert any location format to coordinates
- **Intelligent Ranking**: Sort by rating, reviews, and relevance
- **AI Explanations**: Generate explanations for why restaurants match
- **RESTful API**: Clean, documented endpoints
- **CORS Enabled**: Ready for frontend integration

## Architecture

```
API Request
    ↓
AI Parser → Extract preferences from text
    ↓
Geocoding Service → Convert location to coordinates
    ↓
Places Search Service → Find restaurants via Google Places
    ↓
AI Ranker → Generate match explanations
    ↓
API Response
```

## Tech Stack

- **FastAPI** - Modern Python web framework
- **Pydantic** - Data validation
- **googlemaps** - Google Maps APIs client
- **Anthropic SDK** - Claude API client
- **OpenAI SDK** - GPT API client (alternative)
- **Uvicorn** - ASGI server

## Prerequisites

1. **Python 3.9+** installed
2. **Google Cloud Platform** account with:
   - Geocoding API enabled
   - Places API enabled
   - API key created
3. **AI API key** from either:
   - Anthropic (Claude) - recommended
   - OpenAI (GPT)

## Setup

### 1. Install Dependencies

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
nano .env  # Edit with your API keys
```

**Required variables:**
```bash
GOOGLE_MAPS_API_KEY=your_google_key
ANTHROPIC_API_KEY=your_anthropic_key  # OR openai key
```

### 3. Run the Server

```bash
# Development mode (with auto-reload)
python -m src.main

# Or using uvicorn directly
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- **API**: http://localhost:8000
- **Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### POST /api/search

Search for restaurants based on location and preferences.

**Request:**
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
      "aiExplanation": "This restaurant matches your preferences because...",
      "googleMapsUrl": "https://maps.google.com/?cid=..."
    }
  ],
  "message": null
}
```

### GET /api/health

Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "service": "restaurant-finder-api"
}
```

## Project Structure

```
backend/
├── src/
│   ├── main.py              # FastAPI app entry point
│   ├── config.py            # Settings and configuration
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py        # API endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   ├── ai_parser.py     # AI preference parsing
│   │   ├── geocoding.py     # Location to coordinates
│   │   └── places_search.py # Google Places search
│   └── models/
│       ├── __init__.py
│       └── schemas.py       # Pydantic models
├── tests/                   # Unit tests
├── requirements.txt         # Python dependencies
├── .env.example            # Environment template
└── README.md               # This file
```

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `GOOGLE_MAPS_API_KEY` | Google Cloud API key | Required |
| `ANTHROPIC_API_KEY` | Claude API key | Optional |
| `OPENAI_API_KEY` | OpenAI API key | Optional |
| `API_HOST` | Server host | 0.0.0.0 |
| `API_PORT` | Server port | 8000 |
| `DEFAULT_SEARCH_RADIUS` | Search radius in meters | 5000 |
| `MAX_RESULTS` | Max restaurants returned | 10 |
| `MIN_RATING` | Minimum rating filter | 3.5 |
| `CORS_ORIGINS` | Allowed CORS origins | ["http://localhost:3000"] |

### AI Provider Selection

The backend automatically selects the AI provider based on available API keys:
1. **Anthropic Claude** (if `ANTHROPIC_API_KEY` is set) - preferred
2. **OpenAI GPT** (if `OPENAI_API_KEY` is set) - fallback
3. **Simple parser** (if no AI keys) - basic keyword matching

## API Keys Setup

### Google Cloud Platform

1. Go to https://console.cloud.google.com/
2. Create a new project or select existing
3. Enable APIs:
   - Go to "APIs & Services" > "Library"
   - Enable "Geocoding API"
   - Enable "Places API"
4. Create credentials:
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "API Key"
   - (Optional) Restrict the key to Geocoding and Places APIs
5. Copy the API key to `.env`

### Anthropic Claude API

1. Go to https://console.anthropic.com/
2. Sign up or log in
3. Go to "API Keys"
4. Click "Create Key"
5. Copy the key to `.env`

### OpenAI API (Alternative)

1. Go to https://platform.openai.com/
2. Sign up or log in
3. Go to "API Keys"
4. Click "Create new secret key"
5. Copy the key to `.env`

## Testing

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=src tests/

# Run specific test
pytest tests/test_api.py
```

## Development

### Auto-reload

The server runs with auto-reload enabled by default in development:
```bash
python -m src.main
```

### API Documentation

FastAPI automatically generates interactive API documentation:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Logging

Logs are output to console with INFO level by default. Adjust in `src/main.py`:
```python
logging.basicConfig(level=logging.DEBUG)
```

## Deployment

### Production Server

```bash
# Install production server
pip install gunicorn

# Run with gunicorn
gunicorn src.main:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000
```

### Docker

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Environment Variables for Production

Set these in your deployment platform:
```bash
GOOGLE_MAPS_API_KEY=your_key
ANTHROPIC_API_KEY=your_key
CORS_ORIGINS=["https://yourdomain.com"]
```

## Troubleshooting

### "No module named 'src'"

Run from the backend directory:
```bash
cd backend
python -m src.main
```

### "Invalid API key" errors

- Check your `.env` file exists and has the correct keys
- Verify API keys are valid and not expired
- Ensure Google Cloud APIs are enabled

### "No restaurants found"

- Check if location is valid
- Try increasing `DEFAULT_SEARCH_RADIUS` in `.env`
- Lower `MIN_RATING` threshold
- Verify Google Places API is enabled and has quota

### CORS errors

Add your frontend URL to `CORS_ORIGINS` in `.env`:
```bash
CORS_ORIGINS=["http://localhost:3000","https://yourdomain.com"]
```

## Performance Optimization

1. **Caching**: Add Redis for geocoding and popular search results
2. **Rate Limiting**: Implement rate limiting to prevent API quota exhaustion
3. **Async Operations**: Most operations are already async
4. **Connection Pooling**: Consider pooling for Google API connections

## Cost Considerations

- **Google Places API**: ~$17 per 1000 requests (Places Search)
- **Google Geocoding API**: ~$5 per 1000 requests
- **Claude API**: ~$0.003 per 1K input tokens, ~$0.015 per 1K output tokens
- **OpenAI GPT-3.5**: ~$0.0005 per 1K input tokens, ~$0.0015 per 1K output tokens

**Estimated cost per search**: $0.02 - $0.05

## License

MIT
