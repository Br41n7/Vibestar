"""
Context processors for dashboard app.
"""


def subscription_context(request):
    """Add subscription information to all templates."""
    if request.user.is_authenticated:
        return {
            'user_subscription_tier': request.user.subscription_tier,
            'user_is_subscribed': request.user.is_subscribed,
            'user_api_calls_remaining': request.user.api_calls_limit - request.user.api_calls_count,
            'user_api_calls_limit': request.user.api_calls_limit,
            'user_api_calls_percentage': (request.user.api_calls_count / request.user.api_calls_limit * 100) if request.user.api_calls_limit > 0 else 0,
        }
    return {}