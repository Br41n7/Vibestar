# Quick Start Guide

Get up and running with the Django SaaS Platform in 5 minutes!

## Prerequisites

- Python 3.11+
- pip
- Git

## Installation (5 Steps)

### 1. Clone and Setup

```bash
git clone https://github.com/br41n7/Vibestar.git
cd Vibestar
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
OPENAI_API_KEY=sk-your-openai-key
STRIPE_PUBLIC_KEY=pk_test_your-key
STRIPE_SECRET_KEY=sk_test_your-key
```

### 3. Setup Database

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 4. Create Directories

```bash
mkdir -p static staticfiles media
```

### 5. Run Server

```bash
python manage.py runserver
```

Visit http://localhost:8000 🎉

## First Steps

1. **Access Admin Panel**: http://localhost:8000/admin
2. **Sign Up**: http://localhost:8000/accounts/signup/
3. **Dashboard**: http://localhost:8000/dashboard/
4. **AI Assistant**: http://localhost:8000/dashboard/ai-assistant/

## Test AI Features

### Code Generation
```
1. Go to AI Assistant
2. Select "Code Generation" tab
3. Choose language (Python)
4. Enter prompt: "Create a function to calculate fibonacci numbers"
5. Click "Generate Code"
6. Click "Execute" to run the code
```

### Data Analysis
```
1. Select "Data Analysis" tab
2. Upload a CSV file
3. Enter analysis prompt: "Find correlations and trends"
4. Click "Analyze Data"
```

### Document Generation
```
1. Select "Document Generation" tab
2. Choose document type (Word/PowerPoint/Excel)
3. Enter title and prompt
4. Click "Generate Document"
5. Download the generated file
```

### Web Research
```
1. Select "Web Research" tab
2. Enter research query
3. Click "Research Topic"
4. View summary and sources
```

## Stripe Test Mode

Use these test cards:
- Success: `4242 4242 4242 4242`
- Decline: `4000 0000 0000 0002`
- Any future expiry date and CVC

## Common Commands

```bash
# Create superuser
python manage.py createsuperuser

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic

# Run tests
python manage.py test

# Access Django shell
python manage.py shell
```

## Project Structure

```
django-saas-platform/
├── users/              # User authentication
├── dashboard/          # Main dashboard
├── ai_tools/          # AI features
├── payments/          # Stripe integration
├── templates/         # HTML templates
├── static/           # CSS, JS, images
└── media/            # User uploads
```

## Key URLs

- Home: `/`
- Dashboard: `/dashboard/`
- AI Assistant: `/dashboard/ai-assistant/`
- Pricing: `/payments/pricing/`
- Profile: `/users/profile/`
- Admin: `/admin/`

## Environment Variables

Required:
- `SECRET_KEY` - Django secret key
- `OPENAI_API_KEY` - OpenAI API key
- `STRIPE_PUBLIC_KEY` - Stripe public key
- `STRIPE_SECRET_KEY` - Stripe secret key

Optional:
- `DEBUG` - Debug mode (True/False)
- `DATABASE_URL` - PostgreSQL connection string
- `ALLOWED_HOSTS` - Comma-separated hosts

## Troubleshooting

**Port already in use:**
```bash
python manage.py runserver 8001
```

**Static files not loading:**
```bash
python manage.py collectstatic --clear
```

**Database errors:**
```bash
python manage.py migrate --run-syncdb
```

## Next Steps

1. Read the full [README.md](README.md)
2. Check [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed setup
3. Review [DEPLOYMENT.md](DEPLOYMENT.md) for production deployment
4. Explore the code and customize!

## Getting Help

- Documentation: See README.md
- Issues: Create GitHub issue
- Email: iyanuolalegan1@gmail.com

## Resources

- [Django Docs](https://docs.djangoproject.com/)
- [Stripe Docs](https://stripe.com/docs)
- [OpenAI Docs](https://platform.openai.com/docs)
- [Bootstrap Docs](https://getbootstrap.com/docs/)

Happy coding! 🚀