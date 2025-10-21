from django.urls import path
from . import views

app_name = 'ai_tools'

urlpatterns = [
    # AJAX endpoints
    path('generate-code/', views.generate_code_ajax, name='generate_code'),
    path('execute-code/', views.execute_code_ajax, name='execute_code'),
    path('analyze-dataset/', views.analyze_dataset_ajax, name='analyze_dataset'),
    path('generate-document/', views.generate_document_ajax, name='generate_document'),
    path('research-topic/', views.research_topic_ajax, name='research_topic'),
    
    # List views
    path('code-snippets/', views.code_snippets_list, name='code_snippets'),
    path('data-analyses/', views.data_analyses_list, name='data_analyses'),
    path('documents/', views.documents_list, name='documents'),
    path('research/', views.research_list, name='research'),
]