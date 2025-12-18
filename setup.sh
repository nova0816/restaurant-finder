#!/bin/bash

# Restaurant Finder - Quick Setup Script

echo "========================================="
echo "  Restaurant Finder - Setup Script"
echo "========================================="
echo ""

# Check if running in restaurant-finder directory
if [ ! -d "frontend" ] || [ ! -d "backend" ]; then
    echo "❌ Error: Please run this script from the restaurant-finder directory"
    exit 1
fi

echo "📦 Setting up Frontend..."
cd frontend
if [ ! -f ".env.local" ]; then
    cp .env.local.example .env.local
    echo "✅ Created frontend/.env.local"
else
    echo "⏭️  frontend/.env.local already exists"
fi

if [ ! -d "node_modules" ]; then
    echo "📥 Installing frontend dependencies..."
    npm install
    echo "✅ Frontend dependencies installed"
else
    echo "⏭️  Frontend dependencies already installed"
fi

cd ..

echo ""
echo "🐍 Setting up Backend..."
cd backend

if [ ! -d "venv" ]; then
    echo "🔧 Creating Python virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "⏭️  Virtual environment already exists"
fi

echo "📥 Activating virtual environment and installing dependencies..."
source venv/bin/activate
pip install -r requirements.txt
echo "✅ Backend dependencies installed"

if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "✅ Created backend/.env"
    echo ""
    echo "⚠️  IMPORTANT: Edit backend/.env and add your API keys:"
    echo "   - GOOGLE_MAPS_API_KEY"
    echo "   - ANTHROPIC_API_KEY (or OPENAI_API_KEY)"
else
    echo "⏭️  backend/.env already exists"
fi

cd ..

echo ""
echo "========================================="
echo "✅ Setup Complete!"
echo "========================================="
echo ""
echo "Next steps:"
echo "1. Edit backend/.env with your API keys"
echo "2. Start the backend: cd backend && source venv/bin/activate && python run.py"
echo "3. Start the frontend: cd frontend && npm run dev"
echo "4. Open http://localhost:3000"
echo ""
echo "See README.md for detailed instructions."
