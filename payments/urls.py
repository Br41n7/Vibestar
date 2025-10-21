from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('pricing/', views.pricing_view, name='pricing'),
    path('create-checkout-session/', views.create_checkout_session, name='create_checkout_session'),
    path('success/', views.subscription_success, name='success'),
    path('cancel-subscription/', views.subscription_cancel, name='cancel_subscription'),
    path('webhook/', views.stripe_webhook, name='webhook'),
    path('billing-history/', views.billing_history, name='billing_history'),
    path('usage-stats/', views.usage_stats, name='usage_stats'),
]