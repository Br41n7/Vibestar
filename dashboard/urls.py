from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard_home, name='home'),
    path('ai-assistant/', views.ai_assistant, name='ai_assistant'),
]