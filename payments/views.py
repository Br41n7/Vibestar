from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponse
from django.conf import settings
from django.contrib import messages
import stripe
import json

from .models import Subscription, Payment, UsageLog

# Initialize Stripe
stripe.api_key = settings.STRIPE_SECRET_KEY


@login_required
def pricing_view(request):
    """Display pricing plans."""
    plans = [
        {
            'name': 'Basic',
            'price': 9.99,
            'tier': 'basic',
            'features': [
                '100 AI requests per month',
                'Code generation',
                'Basic data analysis',
                'Email support',
            ],
            'price_id': settings.STRIPE_PRICE_ID_BASIC,
        },
        {
            'name': 'Pro',
            'price': 29.99,
            'tier': 'pro',
            'features': [
                '1,000 AI requests per month',
                'Advanced code generation',
                'Full data analysis suite',
                'Document & slide generation',
                'Web research capabilities',
                'Priority support',
            ],
            'price_id': settings.STRIPE_PRICE_ID_PRO,
            'popular': True,
        },
        {
            'name': 'Enterprise',
            'price': 99.99,
            'tier': 'enterprise',
            'features': [
                '10,000 AI requests per month',
                'All Pro features',
                'Custom integrations',
                'Dedicated support',
                'SLA guarantee',
            ],
            'price_id': settings.STRIPE_PRICE_ID_ENTERPRISE,
        },
    ]
    
    context = {
        'plans': plans,
        'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
    }
    return render(request, 'payments/pricing.html', context)


@login_required
def create_checkout_session(request):
    """Create a Stripe checkout session."""
    if request.method == 'POST':
        data = json.loads(request.body)
        price_id = data.get('price_id')
        
        try:
            # Create or get Stripe customer
            if not request.user.subscription or not request.user.subscription.stripe_customer_id:
                customer = stripe.Customer.create(
                    email=request.user.email,
                    name=request.user.get_full_name(),
                )
                customer_id = customer.id
            else:
                customer_id = request.user.subscription.stripe_customer_id
            
            # Create checkout session
            checkout_session = stripe.checkout.Session.create(
                customer=customer_id,
                payment_method_types=['card'],
                line_items=[{
                    'price': price_id,
                    'quantity': 1,
                }],
                mode='subscription',
                success_url=request.build_absolute_uri('/payments/success/'),
                cancel_url=request.build_absolute_uri('/payments/pricing/'),
                metadata={
                    'user_id': request.user.id,
                }
            )
            
            return JsonResponse({'sessionId': checkout_session.id})
        
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Invalid request method'}, status=400)


@login_required
def subscription_success(request):
    """Handle successful subscription."""
    messages.success(request, 'Subscription activated successfully!')
    return redirect('dashboard:home')


@login_required
def subscription_cancel(request):
    """Cancel user subscription."""
    try:
        subscription = request.user.subscription
        if subscription and subscription.stripe_subscription_id:
            # Cancel at period end
            stripe.Subscription.modify(
                subscription.stripe_subscription_id,
                cancel_at_period_end=True
            )
            subscription.cancel_at_period_end = True
            subscription.save()
            messages.success(request, 'Your subscription will be canceled at the end of the billing period.')
        else:
            messages.error(request, 'No active subscription found.')
    except Exception as e:
        messages.error(request, f'Error canceling subscription: {str(e)}')
    
    return redirect('users:settings')


@csrf_exempt
def stripe_webhook(request):
    """Handle Stripe webhooks."""
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError:
        return HttpResponse(status=400)
    except stripe.error.SignatureVerificationError:
        return HttpResponse(status=400)
    
    # Handle the event
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        handle_checkout_session(session)
    
    elif event['type'] == 'customer.subscription.updated':
        subscription = event['data']['object']
        handle_subscription_update(subscription)
    
    elif event['type'] == 'customer.subscription.deleted':
        subscription = event['data']['object']
        handle_subscription_deleted(subscription)
    
    elif event['type'] == 'invoice.payment_succeeded':
        invoice = event['data']['object']
        handle_invoice_paid(invoice)
    
    elif event['type'] == 'invoice.payment_failed':
        invoice = event['data']['object']
        handle_invoice_failed(invoice)
    
    return HttpResponse(status=200)


def handle_checkout_session(session):
    """Handle completed checkout session."""
    customer_id = session.get('customer')
    subscription_id = session.get('subscription')
    user_id = session.get('metadata', {}).get('user_id')
    
    if user_id:
        from users.models import CustomUser
        try:
            user = CustomUser.objects.get(id=user_id)
            
            # Get subscription details from Stripe
            stripe_subscription = stripe.Subscription.retrieve(subscription_id)
            price_id = stripe_subscription['items']['data'][0]['price']['id']
            
            # Determine tier based on price_id
            tier = 'basic'
            if price_id == settings.STRIPE_PRICE_ID_PRO:
                tier = 'pro'
            elif price_id == settings.STRIPE_PRICE_ID_ENTERPRISE:
                tier = 'enterprise'
            
            # Create or update subscription
            subscription, created = Subscription.objects.update_or_create(
                user=user,
                defaults={
                    'tier': tier,
                    'status': 'active',
                    'stripe_customer_id': customer_id,
                    'stripe_subscription_id': subscription_id,
                    'stripe_price_id': price_id,
                }
            )
            
            # Update user
            user.is_subscribed = True
            user.subscription_tier = tier
            user.update_subscription_limits()
            
        except Exception as e:
            print(f"Error handling checkout session: {e}")


def handle_subscription_update(stripe_subscription):
    """Handle subscription update."""
    try:
        subscription = Subscription.objects.get(
            stripe_subscription_id=stripe_subscription['id']
        )
        subscription.status = stripe_subscription['status']
        subscription.save()
        
        # Update user status
        user = subscription.user
        user.is_subscribed = subscription.status == 'active'
        user.save()
        
    except Subscription.DoesNotExist:
        pass


def handle_subscription_deleted(stripe_subscription):
    """Handle subscription deletion."""
    try:
        subscription = Subscription.objects.get(
            stripe_subscription_id=stripe_subscription['id']
        )
        subscription.status = 'canceled'
        subscription.save()
        
        # Update user
        user = subscription.user
        user.is_subscribed = False
        user.subscription_tier = 'free'
        user.update_subscription_limits()
        
    except Subscription.DoesNotExist:
        pass


def handle_invoice_paid(invoice):
    """Handle successful invoice payment."""
    customer_id = invoice.get('customer')
    amount = invoice.get('amount_paid', 0) / 100  # Convert from cents
    
    try:
        subscription = Subscription.objects.get(stripe_customer_id=customer_id)
        
        # Create payment record
        Payment.objects.create(
            user=subscription.user,
            subscription=subscription,
            amount=amount,
            currency=invoice.get('currency', 'usd').upper(),
            status='succeeded',
            stripe_payment_intent_id=invoice.get('payment_intent'),
            stripe_invoice_id=invoice.get('id'),
            description=f"Payment for {subscription.tier} subscription"
        )
        
    except Subscription.DoesNotExist:
        pass


def handle_invoice_failed(invoice):
    """Handle failed invoice payment."""
    customer_id = invoice.get('customer')
    
    try:
        subscription = Subscription.objects.get(stripe_customer_id=customer_id)
        subscription.status = 'past_due'
        subscription.save()
        
    except Subscription.DoesNotExist:
        pass


@login_required
def billing_history(request):
    """Display user's billing history."""
    payments = Payment.objects.filter(user=request.user)
    
    context = {
        'payments': payments,
    }
    return render(request, 'payments/billing_history.html', context)


@login_required
def usage_stats(request):
    """Display user's usage statistics."""
    usage_logs = UsageLog.objects.filter(user=request.user)[:100]
    
    # Calculate statistics
    total_requests = usage_logs.count()
    total_tokens = sum(log.tokens_used for log in usage_logs)
    total_cost = sum(log.cost for log in usage_logs)
    
    # Group by action
    action_stats = {}
    for log in usage_logs:
        if log.action not in action_stats:
            action_stats[log.action] = {'count': 0, 'tokens': 0}
        action_stats[log.action]['count'] += 1
        action_stats[log.action]['tokens'] += log.tokens_used
    
    context = {
        'usage_logs': usage_logs,
        'total_requests': total_requests,
        'total_tokens': total_tokens,
        'total_cost': total_cost,
        'action_stats': action_stats,
    }
    return render(request, 'payments/usage_stats.html', context)