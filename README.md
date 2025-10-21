# Django SaaS Platform with AI Assistant

A complete, production-ready Django-based SaaS web application featuring an AI-powered assistant with code generation, data analysis, document creation, and web research capabilities.

## 🚀 Features

### Core Features
- **User Authentication**: Complete signup, login, logout, and profile management using Django Allauth
- **Subscription Management**: Stripe integration with multiple pricing tiers (Free, Basic, Pro, Enterprise)
- **AI Assistant**: Powered by OpenAI GPT-4 with multiple capabilities:
  - Code generation and execution (Python, JavaScript, HTML, CSS, SQL, Java)
  - Dataset analysis (CSV/Excel files)
  - Document generation (Word, PowerPoint, Excel)
  - Web research with summarization
- **Responsive Dashboard**: Bootstrap 5 design with real-time AJAX interactions
- **Usage Tracking**: Monitor API calls, tokens used, and costs
- **Admin Panel**: Comprehensive admin interface for managing users, subscriptions, and usage

### Technical Features
- Modular Django app architecture
- PostgreSQL database support
- Static file handling with WhiteNoise
- Stripe webhook integration
- AJAX-powered UI for seamless user experience
- RESTful API endpoints
- Secure authentication and authorization
- Production-ready deployment configuration

## 📋 Prerequisites

- Python 3.11+
- PostgreSQL (for production) or SQLite (for development)
- Node.js 20+ (for JavaScript execution)
- Stripe account (for payments)
- OpenAI API key (for AI features)

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/br41n7/Vibestar.git
cd Vibestar
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and configure the following:

```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (for local development)
DATABASE_URL=postgresql://user:password@localhost:5432/saas_db

# Stripe Configuration
STRIPE_PUBLIC_KEY=pk_test_your_key_here
STRIPE_SECRET_KEY=sk_test_your_key_here
STRIPE_WEBHOOK_SECRET=whsec_your_webhook_secret_here

# Stripe Price IDs (create these in Stripe Dashboard)
STRIPE_PRICE_ID_BASIC=price_basic_monthly
STRIPE_PRICE_ID_PRO=price_pro_monthly
STRIPE_PRICE_ID_ENTERPRISE=price_enterprise_monthly

# OpenAI Configuration
OPENAI_API_KEY=sk-your-openai-api-key-here
```

### 5. Database Setup

```bash
# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Create static files directories
mkdir -p static staticfiles media
```

### 6. Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### 7. Run Development Server

```bash
python manage.py runserver
```

Visit `http://localhost:8000` to access the application.

## 🏗️ Project Structure

```
django-saas-platform/
├── saas_project/           # Main project configuration
│   ├── settings.py         # Django settings
│   ├── urls.py            # URL routing
│   └── wsgi.py            # WSGI configuration
├── users/                  # User authentication app
│   ├── models.py          # Custom user model
│   ├── views.py           # User views
│   ├── forms.py           # User forms
│   └── admin.py           # User admin
├── dashboard/              # Dashboard app
│   ├── views.py           # Dashboard views
│   ├── urls.py            # Dashboard URLs
│   └── context_processors.py
├── ai_tools/               # AI functionality app
│   ├── models.py          # AI models (snippets, analyses, etc.)
│   ├── views.py           # AI views and AJAX endpoints
│   ├── ai_service.py      # OpenAI integration
│   └── document_generator.py  # Document generation
├── payments/               # Payment and subscription app
│   ├── models.py          # Subscription and payment models
│   ├── views.py           # Payment views and webhooks
│   └── admin.py           # Payment admin
├── templates/              # HTML templates
│   ├── base.html          # Base template
│   ├── home.html          # Landing page
│   ├── dashboard/         # Dashboard templates
│   ├── users/             # User templates
│   ├── payments/          # Payment templates
│   └── ai_tools/          # AI tools templates
├── static/                 # Static files
│   ├── css/               # CSS files
│   └── js/                # JavaScript files
├── media/                  # User uploaded files
├── requirements.txt        # Python dependencies
├── manage.py              # Django management script
├── Procfile               # Heroku/Render deployment
├── render.yaml            # Render deployment config
└── README.md              # This file
```

## 🎨 App Architecture

### Users App
- Custom user model with email authentication
- Profile management
- Subscription tier tracking
- API usage limits

### Dashboard App
- Main dashboard with statistics
- AI assistant interface
- Recent activity display
- Usage visualization

### AI Tools App
- Code generation and execution
- Dataset analysis
- Document generation (Word, PowerPoint, Excel)
- Web research and summarization
- AJAX endpoints for real-time processing

### Payments App
- Stripe checkout integration
- Subscription management
- Webhook handling
- Billing history
- Usage tracking and analytics

## 🔧 Configuration

### Stripe Setup

1. Create a Stripe account at https://stripe.com
2. Get your API keys from the Stripe Dashboard
3. Create products and prices in Stripe Dashboard:
   - Basic Plan: $9.99/month
   - Pro Plan: $29.99/month
   - Enterprise Plan: $99.99/month
4. Copy the price IDs to your `.env` file
5. Set up webhook endpoint: `https://yourdomain.com/payments/webhook/`
6. Add webhook secret to `.env`

### OpenAI Setup

1. Create an OpenAI account at https://openai.com
2. Generate an API key
3. Add the key to your `.env` file
4. Ensure you have credits in your OpenAI account

### Database Configuration

For PostgreSQL (recommended for production):

```bash
# Install PostgreSQL
# Create database
createdb saas_database

# Update DATABASE_URL in .env
DATABASE_URL=postgresql://username:password@localhost:5432/saas_database
```

## 🚀 Deployment

### Deploying to Render

1. Push your code to GitHub
2. Create a new Web Service on Render
3. Connect your GitHub repository
4. Render will automatically detect `render.yaml`
5. Add environment variables in Render Dashboard
6. Deploy!

The `render.yaml` file includes:
- Web service configuration
- PostgreSQL database setup
- Environment variables
- Build and start commands

### Environment Variables for Production

Set these in your Render Dashboard:

```
SECRET_KEY=<generate-a-secure-key>
DEBUG=False
ALLOWED_HOSTS=.onrender.com
DATABASE_URL=<automatically-set-by-render>
STRIPE_PUBLIC_KEY=<your-stripe-public-key>
STRIPE_SECRET_KEY=<your-stripe-secret-key>
STRIPE_WEBHOOK_SECRET=<your-webhook-secret>
STRIPE_PRICE_ID_BASIC=<your-basic-price-id>
STRIPE_PRICE_ID_PRO=<your-pro-price-id>
STRIPE_PRICE_ID_ENTERPRISE=<your-enterprise-price-id>
OPENAI_API_KEY=<your-openai-key>
```

## 📱 Usage

### For Users

1. **Sign Up**: Create an account with email
2. **Choose Plan**: Select a subscription tier
3. **Access Dashboard**: View your statistics and recent activity
4. **Use AI Assistant**: 
   - Generate code in multiple languages
   - Analyze CSV/Excel datasets
   - Create documents, presentations, spreadsheets
   - Research topics online
5. **Manage Subscription**: Upgrade, downgrade, or cancel anytime

### For Administrators

1. Access admin panel at `/admin`
2. Manage users and subscriptions
3. View usage statistics
4. Monitor payments
5. Reset API call limits
6. Upgrade/downgrade user tiers

## 🔒 Security Features

- CSRF protection
- SQL injection prevention
- XSS protection
- Secure password hashing
- HTTPS enforcement in production
- Secure session management
- Rate limiting on API endpoints
- Input validation and sanitization

## 🧪 Testing

```bash
# Run tests
python manage.py test

# Run specific app tests
python manage.py test users
python manage.py test ai_tools
python manage.py test payments
```

## 📊 API Endpoints

### AI Tools Endpoints

- `POST /ai/generate-code/` - Generate code
- `POST /ai/execute-code/` - Execute code
- `POST /ai/analyze-dataset/` - Analyze dataset
- `POST /ai/generate-document/` - Generate document
- `POST /ai/research-topic/` - Research topic

### Payment Endpoints

- `GET /payments/pricing/` - View pricing plans
- `POST /payments/create-checkout-session/` - Create Stripe checkout
- `POST /payments/webhook/` - Stripe webhook handler
- `GET /payments/billing-history/` - View billing history
- `GET /payments/usage-stats/` - View usage statistics

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📝 License

This project is licensed under the MIT License.

## 🆘 Support

For support, email iyanuolalegan1@gmail.com or create an issue in the repository.

## 🙏 Acknowledgments

- Django framework
- Bootstrap 5
- OpenAI GPT-4
- Stripe
- All open-source contributors

## 📚 Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Stripe Documentation](https://stripe.com/docs)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)

## 🔄 Version History

- v1.0.0 - Initial release with core features
  - User authentication
  - Stripe integration
  - AI assistant with 4 main features
  - Responsive dashboard
  - Admin panel

## 🗺️ Roadmap

- [ ] Add more AI models (Claude, Gemini)
- [ ] Implement team collaboration features
- [ ] Add API rate limiting
- [ ] Create mobile app
- [ ] Add more document templates
- [ ] Implement real-time notifications
- [ ] Add data visualization tools
- [ ] Create API documentation with Swagger
- [ ] Add virtual computer to run,test the code also have editor and terminal# Vibestar
