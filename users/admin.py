from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    """Custom admin for CustomUser model."""
    
    list_display = ['email', 'username', 'first_name', 'last_name', 'subscription_tier', 
                    'is_subscribed', 'api_calls_count', 'api_calls_limit', 'is_staff']
    list_filter = ['is_staff', 'is_superuser', 'is_active', 'subscription_tier', 'is_subscribed']
    search_fields = ['email', 'username', 'first_name', 'last_name', 'company']
    ordering = ['-created_at']
    
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {
            'fields': ('phone_number', 'company', 'avatar', 'bio')
        }),
        ('Subscription', {
            'fields': ('is_subscribed', 'subscription_tier', 'api_calls_count', 'api_calls_limit')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at']
    
    actions = ['reset_api_calls', 'upgrade_to_basic', 'upgrade_to_pro']
    
    def reset_api_calls(self, request, queryset):
        """Admin action to reset API calls for selected users."""
        for user in queryset:
            user.reset_api_calls()
        self.message_user(request, f"API calls reset for {queryset.count()} users.")
    reset_api_calls.short_description = "Reset API calls counter"
    
    def upgrade_to_basic(self, request, queryset):
        """Admin action to upgrade users to Basic tier."""
        queryset.update(subscription_tier='basic', is_subscribed=True)
        for user in queryset:
            user.update_subscription_limits()
        self.message_user(request, f"{queryset.count()} users upgraded to Basic.")
    upgrade_to_basic.short_description = "Upgrade to Basic tier"
    
    def upgrade_to_pro(self, request, queryset):
        """Admin action to upgrade users to Pro tier."""
        queryset.update(subscription_tier='pro', is_subscribed=True)
        for user in queryset:
            user.update_subscription_limits()
        self.message_user(request, f"{queryset.count()} users upgraded to Pro.")
    upgrade_to_pro.short_description = "Upgrade to Pro tier"