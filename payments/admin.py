from django.contrib import admin
from .models import Subscription, Payment, UsageLog


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    """Admin for Subscription model."""
    
    list_display = ['user', 'tier', 'status', 'current_period_end', 'cancel_at_period_end', 'created_at']
    list_filter = ['tier', 'status', 'cancel_at_period_end']
    search_fields = ['user__email', 'stripe_customer_id', 'stripe_subscription_id']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'tier', 'status')
        }),
        ('Stripe Information', {
            'fields': ('stripe_customer_id', 'stripe_subscription_id', 'stripe_price_id')
        }),
        ('Subscription Details', {
            'fields': ('current_period_start', 'current_period_end', 'cancel_at_period_end')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    """Admin for Payment model."""
    
    list_display = ['user', 'amount', 'currency', 'status', 'created_at']
    list_filter = ['status', 'currency', 'created_at']
    search_fields = ['user__email', 'stripe_payment_intent_id', 'stripe_invoice_id']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Payment Information', {
            'fields': ('user', 'subscription', 'amount', 'currency', 'status', 'description')
        }),
        ('Stripe Information', {
            'fields': ('stripe_payment_intent_id', 'stripe_invoice_id')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(UsageLog)
class UsageLogAdmin(admin.ModelAdmin):
    """Admin for UsageLog model."""
    
    list_display = ['user', 'action', 'tokens_used', 'cost', 'created_at']
    list_filter = ['action', 'created_at']
    search_fields = ['user__email', 'details']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Usage Information', {
            'fields': ('user', 'action', 'details', 'tokens_used', 'cost')
        }),
        ('Timestamp', {
            'fields': ('created_at',)
        }),
    )