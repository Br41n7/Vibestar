from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from datetime import timedelta
from django.utils import timezone

from ai_tools.models import CodeSnippet, DataAnalysis, GeneratedDocument, ResearchQuery
from payments.models import UsageLog, Payment


@login_required
def dashboard_home(request):
    """Main dashboard view."""
    user = request.user
    
    # Get recent activity
    recent_snippets = CodeSnippet.objects.filter(user=user)[:5]
    recent_analyses = DataAnalysis.objects.filter(user=user)[:5]
    recent_documents = GeneratedDocument.objects.filter(user=user)[:5]
    recent_research = ResearchQuery.objects.filter(user=user)[:5]
    
    # Get usage statistics
    total_snippets = CodeSnippet.objects.filter(user=user).count()
    total_analyses = DataAnalysis.objects.filter(user=user).count()
    total_documents = GeneratedDocument.objects.filter(user=user).count()
    total_research = ResearchQuery.objects.filter(user=user).count()
    
    # Get usage logs for the last 30 days
    thirty_days_ago = timezone.now() - timedelta(days=30)
    recent_usage = UsageLog.objects.filter(
        user=user,
        created_at__gte=thirty_days_ago
    )
    
    # Calculate usage by action type
    usage_by_action = recent_usage.values('action').annotate(
        count=Count('id'),
        total_tokens=Sum('tokens_used')
    )
    
    # Get recent payments
    recent_payments = Payment.objects.filter(user=user)[:5]
    
    context = {
        'recent_snippets': recent_snippets,
        'recent_analyses': recent_analyses,
        'recent_documents': recent_documents,
        'recent_research': recent_research,
        'total_snippets': total_snippets,
        'total_analyses': total_analyses,
        'total_documents': total_documents,
        'total_research': total_research,
        'usage_by_action': usage_by_action,
        'recent_payments': recent_payments,
    }
    
    return render(request, 'dashboard/home.html', context)


@login_required
def ai_assistant(request):
    """AI Assistant interface view."""
    context = {
        'page_title': 'AI Assistant',
    }
    return render(request, 'dashboard/ai_assistant.html', context)