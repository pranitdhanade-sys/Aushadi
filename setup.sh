#!/bin/bash

# Aushadi E-Commerce Medicine Store - Setup Script

echo "🏥 Aushadi Setup Script"
echo "========================"

# Navigate to backend
cd backend

# Create virtual environment
echo "📦 Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create environment file
echo "🔧 Setting up environment variables..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✅ .env file created. Please update with your credentials."
fi

# Run migrations
echo "🗄️  Running database migrations..."
python manage.py migrate

# Create superuser
echo "👤 Creating superuser..."
python manage.py createsuperuser

echo ""
echo "✅ Backend setup complete!"
echo ""
echo "To start the development server, run:"
echo "  cd backend"
echo "  source venv/bin/activate"
echo "  python manage.py runserver"
echo ""

# Setup frontend
cd ../frontend

echo "📦 Setting up frontend..."
npm install

echo ""
echo "✅ Frontend setup complete!"
echo ""
echo "To start the frontend development server, run:"
echo "  cd frontend"
echo "  npm start"
echo ""
echo "Frontend will be available at http://localhost:3000"
echo "Backend will be available at http://localhost:8000"
