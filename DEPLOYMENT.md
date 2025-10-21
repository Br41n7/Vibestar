# Deployment Guide

This guide covers deploying the Django SaaS Platform to Render.com with PostgreSQL.

## Prerequisites

- GitHub account
- Render account (free tier available)
- Stripe account
- OpenAI API key

## Step 1: Prepare Your Repository

1. Push your code to GitHub:
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-github-repo-url>
git push -u origin main
```

## Step 2: Create Render Account

1. Go to https://render.com
2. Sign up with your GitHub account
3. Authorize Render to access your repositories

## Step 3: Create PostgreSQL Database

1. From Render Dashboard, click "New +"
2. Select "PostgreSQL"
3. Configure:
   - Name: `saas-db`
   - Database: `saas_database`
   - User: `saas_user`
   - Region: Choose closest to your users
   - Plan: Free (or paid for production)
4. Click "Create Database"
5. Wait for database to be created
6. Note the "Internal Database URL" for later

## Step 4: Create Web Service

1. From Render Dashboard, click "New +"
2. Select "Web Service"
3. Connect your GitHub repository
4. Configure:
   - Name: `django-saas-app`
   - Region: Same as database
   - Branch: `main`
   - Runtime: `Python 3`
   - Build Command: `./build.sh`
   - Start Command: `gunicorn saas_project.wsgi:application`
   - Plan: Free (or paid for production)

## Step 5: Configure Environment Variables

In the Render Dashboard for your web service, add these environment variables:

### Required Variables

```
SECRET_KEY=<generate-secure-random-key>
DEBUG=False
ALLOWED_HOSTS=.onrender.com
DJANGO_SETTINGS_MODULE=saas_project.settings
```

### Database (Auto-configured)
```
DATABASE_URL=<from-postgresql-service>
```

### Stripe Configuration
```
STRIPE_PUBLIC_KEY=pk_live_your_key_here
STRIPE_SECRET_KEY=sk_live_your_key_here
STRIPE_WEBHOOK_SECRET=whsec_your_webhook_secret
STRIPE_PRICE_ID_BASIC=price_basic_id
STRIPE_PRICE_ID_PRO=price_pro_id
STRIPE_PRICE_ID_ENTERPRISE=price_enterprise_id
```

### OpenAI Configuration
```
OPENAI_API_KEY=sk-your-openai-key
```

## Step 6: Generate SECRET_KEY

Generate a secure secret key:

```python
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## Step 7: Configure Stripe

### Create Products and Prices

1. Go to Stripe Dashboard > Products
2. Create three products:

**Basic Plan**
- Name: Basic
- Price: $9.99/month
- Recurring: Monthly
- Copy the Price ID (starts with `price_`)

**Pro Plan**
- Name: Pro
- Price: $29.99/month
- Recurring: Monthly
- Copy the Price ID

**Enterprise Plan**
- Name: Enterprise
- Price: $99.99/month
- Recurring: Monthly
- Copy the Price ID

3. Add these Price IDs to Render environment variables

### Configure Webhook

1. Go to Stripe Dashboard > Developers > Webhooks
2. Click "Add endpoint"
3. Endpoint URL: `https://your-app.onrender.com/payments/webhook/`
4. Select events to listen to:
   - `checkout.session.completed`
   - `customer.subscription.updated`
   - `customer.subscription.deleted`
   - `invoice.payment_succeeded`
   - `invoice.payment_failed`
5. Copy the webhook signing secret
6. Add to Render as `STRIPE_WEBHOOK_SECRET`

## Step 8: Deploy

1. Click "Create Web Service" in Render
2. Render will automatically:
   - Install dependencies
   - Run migrations
   - Collect static files
   - Start the application
3. Monitor the deployment logs
4. Once deployed, visit your app URL

## Step 9: Create Superuser

After deployment, create an admin user:

1. Go to Render Dashboard > Your Service
2. Click "Shell" tab
3. Run:
```bash
python manage.py createsuperuser
```
4. Follow prompts to create admin account

## Step 10: Test the Application

1. Visit your app URL
2. Sign up for an account
3. Test AI features
4. Test subscription flow
5. Access admin panel at `/admin`

## Step 11: Configure Custom Domain (Optional)

1. In Render Dashboard, go to Settings
2. Add your custom domain
3. Update DNS records as instructed
4. Update `ALLOWED_HOSTS` in environment variables

## Troubleshooting

### Build Fails

- Check `build.sh` has execute permissions
- Verify all dependencies in `requirements.txt`
- Check Python version compatibility

### Database Connection Issues

- Verify `DATABASE_URL` is set correctly
- Check database is in same region
- Ensure database is running

### Static Files Not Loading

- Verify `collectstatic` ran successfully
- Check `STATIC_ROOT` and `STATIC_URL` settings
- Ensure WhiteNoise is installed

### Stripe Webhook Fails

- Verify webhook URL is correct
- Check webhook secret is set
- Ensure HTTPS is enabled
- Test webhook in Stripe Dashboard

### OpenAI API Errors

- Verify API key is correct
- Check OpenAI account has credits
- Monitor rate limits

## Monitoring and Maintenance

### View Logs

```bash
# In Render Dashboard
Go to Logs tab to view real-time logs
```

### Database Backups

Render automatically backs up PostgreSQL databases on paid plans.

### Scaling

To handle more traffic:
1. Upgrade to paid plan
2. Increase instance size
3. Add more instances
4. Consider CDN for static files

## Security Checklist

- [ ] `DEBUG=False` in production
- [ ] Strong `SECRET_KEY` generated
- [ ] HTTPS enabled (automatic on Render)
- [ ] Database credentials secure
- [ ] API keys in environment variables
- [ ] CSRF protection enabled
- [ ] Secure cookies configured
- [ ] Rate limiting implemented

## Performance Optimization

1. **Database Optimization**
   - Add database indexes
   - Use connection pooling
   - Optimize queries

2. **Caching**
   - Implement Redis caching
   - Cache API responses
   - Use CDN for static files

3. **Monitoring**
   - Set up error tracking (Sentry)
   - Monitor performance (New Relic)
   - Track user analytics

## Backup Strategy

1. **Database Backups**
   - Render provides automatic backups
   - Export data regularly
   - Test restore procedures

2. **Code Backups**
   - Keep code in GitHub
   - Tag releases
   - Maintain changelog

3. **Media Files**
   - Use S3 for media storage
   - Regular backups
   - Implement versioning

## Cost Estimation

### Free Tier
- Web Service: Free (with limitations)
- PostgreSQL: Free (limited storage)
- Total: $0/month

### Production Tier
- Web Service: $7-25/month
- PostgreSQL: $7-15/month
- Stripe: 2.9% + $0.30 per transaction
- OpenAI: Pay per use
- Total: ~$20-50/month + usage

## Support

For deployment issues:
- Render Documentation: https://render.com/docs
- Django Documentation: https://docs.djangoproject.com/
- Community Support: Create an issue in the repository

## Next Steps

After successful deployment:
1. Set up monitoring and alerts
2. Configure backup strategy
3. Implement CI/CD pipeline
4. Add custom domain
5. Set up email service
6. Configure CDN
7. Implement caching
8. Add analytics