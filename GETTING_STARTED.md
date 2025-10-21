# Getting Started with Django SaaS Platform

Welcome! This guide will help you get started with the Django SaaS Platform in just a few minutes.

## What You'll Build

A complete SaaS application with:
- 🤖 AI-powered assistant (code generation, data analysis, document creation, research)
- 💳 Stripe payment integration
- 👥 User authentication and profiles
- 📊 Analytics dashboard
- 🔐 Secure admin panel

## Prerequisites

Before you begin, make sure you have:
- ✅ Python 3.11 or higher installed
- ✅ pip (Python package manager)
- ✅ Git
- ✅ A code editor (VS Code, PyCharm, etc.)
- ✅ OpenAI API key (get one at https://platform.openai.com/)
- ✅ Stripe account (sign up at https://stripe.com/)

## Quick Start (5 Minutes)

### Step 1: Clone and Setup (2 minutes)

```bash
# Clone the repository
git clone https://github.com/br41n7/Vibestar.git
cd Vibestar

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Configure Environment (1 minute)

```bash
# Copy environment template
cp .env.example .env

# Edit .env file and add your keys
# Minimum required:
# - SECRET_KEY (generate one)
# - OPENAI_API_KEY (from OpenAI)
# - STRIPE_PUBLIC_KEY (from Stripe)
# - STRIPE_SECRET_KEY (from Stripe)
```

**Generate SECRET_KEY:**
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### Step 3: Setup Database (1 minute)

```bash
# Run migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser
# Enter email, username, and password when prompted

# Create directories
mkdir -p static staticfiles media
```

### Step 4: Run the Application (1 minute)

```bash
# Start development server
python manage.py runserver
```

🎉 **Done!** Visit http://localhost:8000

## First Steps

### 1. Access the Application

Open your browser and go to:
- **Home Page**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
- **Sign Up**: http://localhost:8000/accounts/signup/

### 2. Create Your First Account

1. Click "Sign Up" in the navigation
2. Enter your email and password
3. Complete registration
4. You'll be redirected to the dashboard

### 3. Explore the Dashboard

After logging in, you'll see:
- **API Usage**: Your current usage and limits
- **Statistics**: Code snippets, analyses, documents created
- **Recent Activity**: Your latest work
- **Quick Actions**: Access AI assistant

### 4. Try the AI Assistant

Click "AI Assistant" to access:

#### Code Generation
1. Select "Code Generation" tab
2. Choose a language (e.g., Python)
3. Enter a prompt: "Create a function to calculate factorial"
4. Click "Generate Code"
5. Click "Execute" to run the code

#### Data Analysis
1. Select "Data Analysis" tab
2. Upload a CSV file (create a sample if needed)
3. Enter analysis prompt: "Summarize the data"
4. Click "Analyze Data"

#### Document Generation
1. Select "Document Generation" tab
2. Choose document type (Word/PowerPoint/Excel)
3. Enter title and description
4. Click "Generate Document"
5. Download the generated file

#### Web Research
1. Select "Web Research" tab
2. Enter a topic: "Latest AI trends"
3. Click "Research Topic"
4. View summary and sources

### 5. Explore Pricing Plans

1. Go to "Pricing" in navigation
2. View available plans:
   - **Free**: 10 API calls/month
   - **Basic**: $9.99/month, 100 calls
   - **Pro**: $29.99/month, 1,000 calls
   - **Enterprise**: $99.99/month, 10,000 calls

### 6. Test Subscription (Test Mode)

1. Click "Subscribe" on any plan
2. Use Stripe test card: `4242 4242 4242 4242`
3. Enter any future expiry date and CVC
4. Complete checkout
5. Your subscription will be activated

### 7. Access Admin Panel

1. Go to http://localhost:8000/admin
2. Login with superuser credentials
3. Explore:
   - Users management
   - Subscriptions
   - Payments
   - Usage logs
   - AI tools data

## Project Structure Overview

```
django-saas-platform/
├── users/              # User authentication
├── dashboard/          # Main dashboard
├── ai_tools/          # AI features
├── payments/          # Stripe integration
├── templates/         # HTML templates
├── static/           # CSS, JS
└── media/            # User uploads
```

## Key Files

- **settings.py**: Django configuration
- **urls.py**: URL routing
- **models.py**: Database models
- **views.py**: View logic
- **forms.py**: Form definitions
- **admin.py**: Admin configuration

## Common Tasks

### Create a New User (via shell)
```bash
python manage.py shell
```
```python
from users.models import CustomUser
user = CustomUser.objects.create_user(
    email='user@example.com',
    username='username',
    password='password123'
)
```

### Reset API Calls
```bash
python manage.py shell
```
```python
from users.models import CustomUser
user = CustomUser.objects.get(email='user@example.com')
user.reset_api_calls()
```

### View All Users
```bash
python manage.py shell
```
```python
from users.models import CustomUser
for user in CustomUser.objects.all():
    print(f"{user.email} - {user.subscription_tier}")
```

## Customization

### Change Branding
Edit `templates/base.html`:
```html
<a class="navbar-brand" href="{% url 'home' %}">
    Your Brand Name
</a>
```

### Modify Pricing
Edit `templates/payments/pricing.html` and update prices.

### Add New AI Features
1. Create new view in `ai_tools/views.py`
2. Add URL in `ai_tools/urls.py`
3. Create template in `templates/ai_tools/`
4. Add AJAX handler in `static/js/ai_assistant.js`

### Customize Dashboard
Edit `templates/dashboard/home.html` to modify layout and content.

## Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Database Errors
```bash
python manage.py migrate --run-syncdb
```

### Static Files Not Loading
```bash
python manage.py collectstatic --clear
```

### OpenAI API Errors
- Check your API key is correct
- Ensure you have credits in your OpenAI account
- Verify the key is in `.env` file

### Stripe Errors
- Ensure you're using test mode keys
- Check webhook secret is correct
- Verify Stripe CLI is running (for local webhooks)

## Next Steps

### For Development
1. Read [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed setup
2. Review [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for API reference
3. Check [FEATURES.md](FEATURES.md) for complete feature list
4. Explore the codebase and make changes

### For Production
1. Read [DEPLOYMENT.md](DEPLOYMENT.md) for deployment guide
2. Set up production environment variables
3. Configure PostgreSQL database
4. Deploy to Render.com or your preferred platform
5. Set up custom domain
6. Configure email service
7. Enable monitoring and backups

### For Learning
1. Study the Django models and relationships
2. Understand the Stripe integration
3. Learn how OpenAI API is integrated
4. Explore AJAX implementations
5. Review security best practices

## Resources

### Documentation
- [README.md](README.md) - Main documentation
- [QUICKSTART.md](QUICKSTART.md) - 5-minute setup
- [SETUP_GUIDE.md](SETUP_GUIDE.md) - Detailed setup
- [DEPLOYMENT.md](DEPLOYMENT.md) - Production deployment
- [API_DOCUMENTATION.md](API_DOCUMENTATION.md) - API reference
- [FEATURES.md](FEATURES.md) - Feature list
- [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Project overview

### External Resources
- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.3/)
- [Stripe Documentation](https://stripe.com/docs)
- [OpenAI API Documentation](https://platform.openai.com/docs)

### Community
- GitHub Issues: Report bugs or request features
- Discussions: Ask questions and share ideas
- Email: support@example.com

## Tips for Success

1. **Start Small**: Begin with basic features and gradually explore advanced ones
2. **Read Documentation**: Comprehensive docs are available for all features
3. **Test Thoroughly**: Use test mode for Stripe before going live
4. **Monitor Usage**: Keep track of API calls and costs
5. **Stay Updated**: Check for updates and security patches
6. **Backup Data**: Regular backups of database and media files
7. **Secure Your App**: Follow security best practices
8. **Optimize Performance**: Monitor and optimize as you scale

## Support

Need help? Here's how to get support:

1. **Documentation**: Check the docs first
2. **GitHub Issues**: Search existing issues or create new one
3. **Community**: Join discussions and forums
4. **Email**: Contact support@example.com

## Contributing

Want to contribute? Great!

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests
5. Submit a pull request

## License

This project is licensed under the MIT License. See LICENSE file for details.

---

**Ready to build something amazing? Let's get started! 🚀**

For detailed instructions, see [SETUP_GUIDE.md](SETUP_GUIDE.md)

For quick deployment, see [DEPLOYMENT.md](DEPLOYMENT.md)

For API reference, see [API_DOCUMENTATION.md](API_DOCUMENTATION.md)