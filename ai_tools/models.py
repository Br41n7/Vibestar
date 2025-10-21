from django.db import models
from django.conf import settings


class CodeSnippet(models.Model):
    """Model to store generated code snippets."""
    
    LANGUAGE_CHOICES = [
        ('python', 'Python'),
        ('javascript', 'JavaScript'),
        ('html', 'HTML'),
        ('css', 'CSS'),
        ('sql', 'SQL'),
        ('java', 'Java'),
        ('cpp', 'C++'),
        ('other', 'Other'),
    ]
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='code_snippets'
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    language = models.CharField(max_length=20, choices=LANGUAGE_CHOICES)
    code = models.TextField()
    prompt = models.TextField()
    output = models.TextField(blank=True, null=True)
    is_executed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.language}"


class DataAnalysis(models.Model):
    """Model to store data analysis results."""
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='data_analyses'
    )
    title = models.CharField(max_length=200)
    dataset_file = models.FileField(upload_to='datasets/')
    analysis_prompt = models.TextField()
    analysis_result = models.TextField()
    visualizations = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Data Analyses'
    
    def __str__(self):
        return f"{self.title} - {self.user.email}"


class GeneratedDocument(models.Model):
    """Model to store generated documents."""
    
    DOCUMENT_TYPE_CHOICES = [
        ('word', 'Word Document'),
        ('pdf', 'PDF'),
        ('presentation', 'Presentation'),
        ('spreadsheet', 'Spreadsheet'),
    ]
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='generated_documents'
    )
    title = models.CharField(max_length=200)
    document_type = models.CharField(max_length=20, choices=DOCUMENT_TYPE_CHOICES)
    prompt = models.TextField()
    file = models.FileField(upload_to='generated_documents/')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.document_type}"


class ResearchQuery(models.Model):
    """Model to store research queries and results."""
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='research_queries'
    )
    query = models.TextField()
    summary = models.TextField()
    sources = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Research Queries'
    
    def __str__(self):
        return f"{self.query[:50]}... - {self.user.email}"