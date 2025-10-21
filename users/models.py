from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class CustomUser(AbstractUser):
    """
    Custom user model extending Django's AbstractUser.
    Uses email as the primary identifier instead of username.
    """
    email = models.EmailField(_('email address'), unique=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    company = models.CharField(max_length=200, blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(max_length=500, blank=True, null=True)
    
    # Subscription tracking
    is_subscribed = models.BooleanField(default=False)
    subscription_tier = models.CharField(
        max_length=20,
        choices=[
            ('free', 'Free'),
            ('basic', 'Basic'),
            ('pro', 'Pro'),
            ('enterprise', 'Enterprise'),
        ],
        default='free'
    )
    
    # Usage tracking
    api_calls_count = models.IntegerField(default=0)
    api_calls_limit = models.IntegerField(default=10)  # Free tier limit
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    class Meta:
        verbose_name = _('user')
        verbose_name_plural = _('users')
    
    def __str__(self):
        return self.email
    
    def get_full_name(self):
        """Return the first_name plus the last_name, with a space in between."""
        full_name = f'{self.first_name} {self.last_name}'
        return full_name.strip() or self.email
    
    def can_make_api_call(self):
        """Check if user has remaining API calls."""
        return self.api_calls_count < self.api_calls_limit
    
    def increment_api_calls(self):
        """Increment the API calls counter."""
        self.api_calls_count += 1
        self.save(update_fields=['api_calls_count'])
    
    def reset_api_calls(self):
        """Reset API calls counter (called monthly)."""
        self.api_calls_count = 0
        self.save(update_fields=['api_calls_count'])
    
    def update_subscription_limits(self):
        """Update API call limits based on subscription tier."""
        limits = {
            'free': 10,
            'basic': 100,
            'pro': 1000,
            'enterprise': 10000,
        }
        self.api_calls_limit = limits.get(self.subscription_tier, 10)
        self.save(update_fields=['api_calls_limit'])