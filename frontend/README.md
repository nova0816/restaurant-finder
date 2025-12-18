# Restaurant Finder - Frontend

AI-powered restaurant search application built with Next.js, TypeScript, and Tailwind CSS.

## Features

- **Two-Input Search Interface**: Separate inputs for location and restaurant preferences
- **AI-Powered**: Natural language processing to understand your preferences
- **Google Places Integration**: Real restaurant data with ratings and reviews
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Real-time Geolocation**: Use your current location with one click
- **Example Prompts**: Quick-fill suggestions for common searches

## Tech Stack

- **Next.js 14+** - React framework with App Router
- **TypeScript** - Type-safe code
- **Tailwind CSS** - Utility-first styling
- **React Hooks** - Modern state management

## Getting Started

### Prerequisites

- Node.js 18+ installed
- npm or yarn package manager
- Backend API running (see backend README)

### Installation

1. Install dependencies:
```bash
npm install
```

2. Create environment file:
```bash
cp .env.local.example .env.local
```

3. Update `.env.local` with your backend API URL:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Development

Run the development server:

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

### Build for Production

```bash
npm run build
npm start
```

## Project Structure

```
frontend/
├── app/
│   ├── layout.tsx          # Root layout with metadata
│   ├── page.tsx            # Main search page
│   └── globals.css         # Global styles
├── components/
│   ├── SearchForm.tsx      # Two-input search form
│   ├── RestaurantCard.tsx  # Individual restaurant display
│   └── ResultsDisplay.tsx  # Results list container
├── lib/
│   └── api.ts              # API client functions
├── types/
│   └── index.ts            # TypeScript type definitions
└── public/                 # Static assets
```

## Usage

1. **Enter Location**: Type an address, landmark, or click the location button
2. **Describe Preferences**: Use natural language to describe your ideal restaurant
   - Example: "Spicy Thai food, budget-friendly, good for groups"
3. **Search**: Click "Search Restaurants" to find matches
4. **View Results**: Browse restaurant cards with ratings, prices, and AI explanations

## API Integration

The frontend communicates with the FastAPI backend at `/api/search`:

**Request:**
```json
{
  "location": "Times Square, NYC",
  "preferences": "Italian food, romantic setting"
}
```

**Response:**
```json
{
  "restaurants": [
    {
      "id": "...",
      "name": "Restaurant Name",
      "rating": 4.5,
      "userRatingsTotal": 1234,
      "priceLevel": 2,
      "address": "123 Main St",
      "googleMapsUrl": "https://...",
      "aiExplanation": "Why this matches..."
    }
  ]
}
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `NEXT_PUBLIC_API_URL` | Backend API URL | `http://localhost:8000` |

## Customization

### Styling

- Edit `app/globals.css` for global styles
- Modify Tailwind classes in components for design changes
- Update `tailwind.config.ts` for theme customization

### Example Prompts

Edit the `examplePrompts` array in `components/SearchForm.tsx` to customize suggestions.

## Deployment

### Vercel (Recommended)

```bash
npm install -g vercel
vercel
```

### Docker

```bash
docker build -t restaurant-finder-frontend .
docker run -p 3000:3000 restaurant-finder-frontend
```

### Other Platforms

Build the production version and serve the `.next` directory with a Node.js server.

## Troubleshooting

### "Failed to search restaurants" error

- Ensure the backend API is running
- Check `NEXT_PUBLIC_API_URL` in `.env.local`
- Verify CORS is configured on the backend

### Geolocation not working

- Ensure you're using HTTPS (required for geolocation)
- Check browser permissions for location access
- Fallback: manually enter coordinates

## License

MIT
