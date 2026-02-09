# Quick Start Guide - Aushadi Medicine Store

## 🚀 Getting Started in 5 Minutes

### 1. Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
cp .env.example .env
# Edit .env with your actual credentials

# Run migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Start server
python manage.py runserver
```

Backend will be available at: **http://localhost:8000**

### 2. Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

Frontend will be available at: **http://localhost:3000**

---

## 📋 Project Components

### Backend Apps
1. **users** - User authentication, profiles, email verification
2. **medications** - Medicine catalog, search, filtering, reviews
3. **orders** - Shopping cart, order management, wishlist
4. **payments** - Payment processing, invoices, refunds
5. **communication** - Email, SMS, WhatsApp, coaching

### Frontend Pages
- Home Page - Landing page with features
- Shop Page - Medicine catalog with filters
- Login/Signup - User authentication
- Dashboard - User profile and orders
- Cart & Checkout - Order processing

---

## 🔑 Key Features Implemented

### Security
- ✅ Password hashing with bcrypt
- ✅ Data encryption with Fernet
- ✅ XSS protection
- ✅ JWT token authentication
- ✅ CSRF protection
- ✅ SSL/HTTPS ready

### Communication
- ✅ Email notifications (Django mail)
- ✅ SMS via Twilio
- ✅ WhatsApp messaging
- ✅ Voice chat support
- ✅ Health coaching sessions

### AI/ML Features
- ✅ Prescription reading (OpenCV + Tesseract)
- ✅ Medicine recommendations
- ✅ Age-wise dosage management
- ✅ NLP for health analysis

### Payment
- ✅ Stripe integration
- ✅ Multiple payment methods
- ✅ Secure card storage (encrypted)
- ✅ Refund management
- ✅ Invoice generation

### DateTime & Session
- ✅ Session timeout (30 minutes)
- ✅ Order delivery estimation
- ✅ Expiry date tracking
- ✅ Refund eligibility window

---

## 🧪 Running Tests

```bash
cd tests
python -m unittest test_aushadi.py -v
```

### Test Categories
- Security Functions (encryption, hashing)
- Email Sending
- SMS & WhatsApp Integration
- DateTime Utilities
- Payment Processing
- Order Management
- Search & Filter
- Prescription Handling

---

## 📧 Configuration Guide

### Email Setup (Gmail)
1. Enable 2-factor authentication
2. Generate app-specific password
3. Add to `.env`:
```
EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### Twilio Setup (SMS/WhatsApp)
1. Create Twilio account
2. Get phone number
3. Copy credentials
4. Add to `.env`:
```
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
TWILIO_PHONE_NUMBER=+1XXXXXXXXXX
```

### Stripe Setup (Payments)
1. Create Stripe account
2. Get API keys
3. Add to `.env`:
```
STRIPE_PUBLIC_KEY=pk_test_xxx
STRIPE_SECRET_KEY=sk_test_xxx
```

---

## 🗄️ Database Models

### Users
- `UserProfile` - User info, age group, medical history
- `LoginHistory` - Track login attempts
- `VerificationToken` - Email verification

### Medications
- `Medicine` - Medicine catalog with age-wise dosages
- `MedicineCategory` - Medicine categories
- `HealthCondition` - Health conditions for recommendations
- `MedicineReview` - Customer reviews

### Orders
- `Cart` - Shopping cart
- `CartItem` - Items in cart
- `Order` - Customer orders
- `OrderItem` - Items in order
- `WishList` - Favorite medicines

### Payments
- `Payment` - Payment records
- `PaymentMethod` - Available payment methods
- `Refund` - Refund requests
- `Invoice` - Order invoices

### Communication
- `Email` - Email records
- `SMS` - SMS records
- `WhatsAppMessage` - WhatsApp messages
- `CoachingSession` - Health coaching
- `VoiceChat` - Consultant calls

---

## 🔌 API Endpoints Overview

### Authentication
- `POST /api/users/register/` - Register
- `POST /api/users/login/` - Login
- `POST /api/users/logout/` - Logout
- `GET /api/users/profile/` - Get profile

### Medicines
- `GET /api/medications/list/` - List medicines
- `POST /api/medications/search/` - Search
- `POST /api/medications/filter/` - Filter
- `GET /api/medications/health-conditions/` - Health conditions

### Orders
- `GET /api/orders/cart/` - Get cart
- `POST /api/orders/create/` - Create order
- `GET /api/orders/list/` - List orders

### Payments
- `POST /api/payments/initiate/` - Initiate payment
- `POST /api/payments/refund/` - Request refund
- `GET /api/payments/invoice/<order_id>/` - Get invoice

### Communication
- `POST /api/communication/email/send/` - Send email
- `POST /api/communication/sms/send/` - Send SMS
- `POST /api/communication/whatsapp/send/` - Send WhatsApp

---

## 📊 Admin Panel

Access at: **http://localhost:8000/admin**

- Username: admin
- Password: (your superuser password)

### Manage:
- Users & Profiles
- Medicines & Categories
- Orders & Payments
- Email/SMS/WhatsApp logs
- Coaching Sessions

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Change port
python manage.py runserver 8001
```

### Database Issues
```bash
# Reset database
python manage.py flush
python manage.py migrate
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### CORS Issues
Add frontend URL to `CORS_ALLOWED_ORIGINS` in settings.py

---

## 📚 Important Files

- `backend/requirements.txt` - Python dependencies
- `backend/.env.example` - Environment template
- `backend/aushadi_store/settings.py` - Django settings
- `frontend/package.json` - NPM dependencies
- `tests/test_aushadi.py` - All unit tests

---

## 🎯 Next Steps

1. **Customize Theme** - Update colors in `frontend/utils/config.js`
2. **Add More Medicines** - Use admin panel or API
3. **Configure Payment** - Setup Stripe webhooks
4. **Deploy** - Use Docker/Heroku/AWS
5. **Optimize** - Setup Redis caching, CDN

---

## 📞 Support

For issues:
- Check logs: `backend/logs/` or console output
- Review `.env` configuration
- Check test suite: `tests/test_aushadi.py`
- Consult README.md for detailed documentation

---

**Happy Coding! 🎉**
