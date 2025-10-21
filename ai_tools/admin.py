from django.contrib import admin
from .models import CodeSnippet, DataAnalysis, GeneratedDocument, ResearchQuery


@admin.register(CodeSnippet)
class CodeSnippetAdmin(admin.ModelAdmin):
    """Admin for CodeSnippet model."""
    
    list_display = ['title', 'user', 'language', 'is_executed', 'created_at']
    list_filter = ['language', 'is_executed', 'created_at']
    search_fields = ['title', 'user__email', 'description', 'code']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'created_at'


@admin.register(DataAnalysis)
class DataAnalysisAdmin(admin.ModelAdmin):
    """Admin for DataAnalysis model."""
    
    list_display = ['title', 'user', 'created_at']
    list_filter = ['created_at']
    search_fields = ['title', 'user__email', 'analysis_prompt']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'


@admin.register(GeneratedDocument)
class GeneratedDocumentAdmin(admin.ModelAdmin):
    """Admin for GeneratedDocument model."""
    
    list_display = ['title', 'user', 'document_type', 'created_at']
    list_filter = ['document_type', 'created_at']
    search_fields = ['title', 'user__email', 'prompt']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'


@admin.register(ResearchQuery)
class ResearchQueryAdmin(admin.ModelAdmin):
    """Admin for ResearchQuery model."""
    
    list_display = ['query_preview', 'user', 'created_at']
    list_filter = ['created_at']
    search_fields = ['query', 'user__email', 'summary']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
    
    def query_preview(self, obj):
        return obj.query[:50] + '...' if len(obj.query) > 50 else obj.query
    query_preview.short_description = 'Query'