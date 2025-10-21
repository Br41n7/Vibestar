# Local Development Setup Guide

Complete guide for setting up the Django SaaS Platform on your local machine.

## System Requirements

- **Operating System**: Windows 10+, macOS 10.14+, or Linux
- **Python**: 3.11 or higher
- **Node.js**: 20.x or higher (for JavaScript execution)
- **PostgreSQL**: 13+ (optional, SQLite works for development)
- **Git**: Latest version
- **RAM**: Minimum 4GB
- **Disk Space**: 2GB free space

## Installation Steps

### 1. Install Python

#### Windows
```bash
# Download from python.org
# Or use Chocolatey
choco install python311
```

#### macOS
```bash
# Using Homebrew
brew install python@3.11
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3.11 python3.11-venv python3-pip
```

### 2. Install Node.js

#### Windows
```bash
# Download from nodejs.org
# Or use Chocolatey
choco install nodejs
```

#### macOS
```bash
brew install node@20
```

#### Linux
```bash
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs
```

### 3. Install PostgreSQL (Optional)

#### Windows
```bash
# Download installer from postgresql.org
# Or use Chocolatey
choco install postgresql
```

#### macOS
```bash
brew install postgresql@15
brew services start postgresql@15
```

#### Linux
```bash
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

### 4. Clone Repository

```bash
git clone https://github.com/br41n7/Vibestar
cd Vibestar
```

### 5. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 6. Install Python Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 7. Configure Environment Variables

```bash
# Copy example environment file
cp .env.example .env

# Edit .env file with your settings
# Windows
notepad .env

# macOS/Linux
nano .env
```

### 8. Configure Database

#### Option A: SQLite (Easiest for Development)

No configuration needed! Django will create `db.sqlite3` automatically.

#### Option B: PostgreSQL (Recommended)

```bash
# Create database
createdb saas_database

# Create user (optional)
psql -c "CREATE USER saas_user WITH PASSWORD 'your_password';"
psql -c "GRANT ALL PRIVILEGES ON DATABASE saas_database TO saas_user;"

# Update .env
DATABASE_URL=postgresql://saas_user:your_password@localhost:5432/saas_database
```

### 9. Run Migrations

```bash
python manage.py migrate
```

### 10. Create Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 11. Create Required Directories

```bash
# Windows
mkdir static staticfiles media media\datasets media\generated_documents media\avatars

# macOS/Linux
mkdir -p static staticfiles media/datasets media/generated_documents media/avatars
```

### 12. Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### 13. Run Development Server

```bash
python manage.py runserver
```

Visit http://localhost:8000 to see your application!

## API Keys Setup

### OpenAI API Key

1. Go to https://platform.openai.com/
2. Sign up or log in
3. Navigate to API Keys section
4. Create new secret key
5. Copy key to `.env` file:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

### Stripe API Keys (Test Mode)

1. Go to https://dashboard.stripe.com/
2. Sign up or log in
3. Switch to "Test mode" (toggle in top right)
4. Go to Developers > API Keys
5. Copy keys to `.env`:
   ```
   STRIPE_PUBLIC_KEY=pk_test_your_key
   STRIPE_SECRET_KEY=sk_test_your_key
   ```

### Create Stripe Products (Test Mode)

1. Go to Products in Stripe Dashboard
2. Create three products:

**Basic Plan**
```
Name: Basic
Price: $9.99
Billing: Monthly recurring
```

**Pro Plan**
```
Name: Pro
Price: $29.99
Billing: Monthly recurring
```

**Enterprise Plan**
```
Name: Enterprise
Price: $99.99
Billing: Monthly recurring
```

3. Copy Price IDs to `.env`:
```
STRIPE_PRICE_ID_BASIC=price_xxx
STRIPE_PRICE_ID_PRO=price_xxx
STRIPE_PRICE_ID_ENTERPRISE=price_xxx
```

### Setup Stripe Webhook (Local Testing)

1. Install Stripe CLI:
```bash
# Windows
scoop install stripe

# macOS
brew install stripe/stripe-cli/stripe

# Linux
wget https://github.com/stripe/stripe-cli/releases/download/v1.19.4/stripe_1.19.4_linux_x86_64.tar.gz
tar -xvf stripe_1.19.4_linux_x86_64.tar.gz
sudo mv stripe /usr/local/bin/
```

2. Login to Stripe:
```bash
stripe login
```

3. Forward webhooks to local server:
```bash
stripe listen --forward-to localhost:8000/payments/webhook/
```

4. Copy webhook signing secret to `.env`:
```
STRIPE_WEBHOOK_SECRET=whsec_xxx
```

## Testing the Application

### 1. Access Admin Panel

1. Go to http://localhost:8000/admin
2. Login with superuser credentials
3. Explore user management, subscriptions, etc.

### 2. Create Test User

1. Go to http://localhost:8000/accounts/signup/
2. Create a new account
3. Verify email (check console if using console backend)

### 3. Test AI Features

1. Login to your account
2. Go to Dashboard
3. Click "AI Assistant"
4. Test each feature:
   - Code Generation
   - Data Analysis (upload sample CSV)
   - Document Generation
   - Web Research

### 4. Test Subscription Flow

1. Go to Pricing page
2. Click "Subscribe" on any plan
3. Use Stripe test card: `4242 4242 4242 4242`
4. Complete checkout
5. Verify subscription in dashboard

## Common Issues and Solutions

### Issue: Port 8000 already in use

```bash
# Find process using port 8000
# Windows
netstat -ano | findstr :8000

# macOS/Linux
lsof -i :8000

# Kill the process or use different port
python manage.py runserver 8001
```

### Issue: Database connection error

```bash
# Check PostgreSQL is running
# Windows
pg_ctl status

# macOS/Linux
sudo systemctl status postgresql

# Restart if needed
sudo systemctl restart postgresql
```

### Issue: Static files not loading

```bash
# Recollect static files
python manage.py collectstatic --clear --noinput
```

### Issue: Module not found

```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Issue: Migration errors

```bash
# Reset migrations (development only!)
python manage.py migrate --fake
python manage.py migrate --fake-initial
```

## Development Workflow

### Making Changes

1. Create a new branch:
```bash
git checkout -b feature/your-feature-name
```

2. Make your changes

3. Run tests:
```bash
python manage.py test
```

4. Commit changes:
```bash
git add .
git commit -m "Description of changes"
```

5. Push to GitHub:
```bash
git push origin feature/your-feature-name
```

### Database Management

```bash
# Create new migration
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Rollback migration
python manage.py migrate app_name migration_name

# Show migrations
python manage.py showmigrations
```

### Shell Access

```bash
# Django shell
python manage.py shell

# Example: Create user programmatically
from users.models import CustomUser
user = CustomUser.objects.create_user(
    email='test@example.com',
    username='testuser',
    password='testpass123'
)
```

## IDE Setup

### VS Code

Recommended extensions:
- Python
- Django
- Pylance
- GitLens
- Prettier

Settings (`.vscode/settings.json`):
```json
{
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black",
    "editor.formatOnSave": true
}
```

### PyCharm

1. Open project
2. Configure Python interpreter (select venv)
3. Enable Django support in Settings
4. Set Django project root
5. Configure database connection

## Useful Commands

```bash
# Create new app
python manage.py startapp app_name

# Create superuser
python manage.py createsuperuser

# Run tests
python manage.py test

# Check for issues
python manage.py check

# Show URLs
python manage.py show_urls

# Clear cache
python manage.py clear_cache

# Load fixtures
python manage.py loaddata fixture_name

# Dump data
python manage.py dumpdata app_name > fixture.json
```

## Next Steps

1. Explore the codebase
2. Read the API documentation
3. Try creating custom features
4. Join the community
5. Contribute to the project

## Getting Help

- Documentation: See README.md
- Issues: Create GitHub issue
- Community: Join Discord/Slack
- Email: iyanuolalegan1@gmail.com

## Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Bootstrap 5 Docs](https://getbootstrap.com/docs/5.3/)
- [Stripe API Docs](https://stripe.com/docs/api)
- [OpenAI API Docs](https://platform.openai.com/docs/)