from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, FileResponse
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.conf import settings
import json
import os

from .models import CodeSnippet, DataAnalysis, GeneratedDocument, ResearchQuery
from .ai_service import AIService
from .document_generator import DocumentGenerator
from payments.models import UsageLog


@login_required
@require_POST
def generate_code_ajax(request):
    """AJAX endpoint for code generation."""
    try:
        # Check API limits
        if not request.user.can_make_api_call():
            return JsonResponse({
                'success': False,
                'error': 'API call limit reached. Please upgrade your plan.'
            }, status=429)
        
        data = json.loads(request.body)
        prompt = data.get('prompt', '')
        language = data.get('language', 'python')
        
        if not prompt:
            return JsonResponse({
                'success': False,
                'error': 'Prompt is required'
            }, status=400)
        
        # Generate code using AI
        result = AIService.generate_code(prompt, language)
        
        if result['success']:
            # Save code snippet
            snippet = CodeSnippet.objects.create(
                user=request.user,
                title=prompt[:100],
                description=prompt,
                language=language,
                code=result['code'],
                prompt=prompt
            )
            
            # Log usage
            UsageLog.objects.create(
                user=request.user,
                action='code_generation',
                details=f"Language: {language}",
                tokens_used=result.get('tokens_used', 0),
                cost=result.get('tokens_used', 0) * 0.00002  # Approximate cost
            )
            
            # Increment API calls
            request.user.increment_api_calls()
            
            return JsonResponse({
                'success': True,
                'code': result['code'],
                'snippet_id': snippet.id,
                'language': language
            })
        else:
            return JsonResponse({
                'success': False,
                'error': result.get('error', 'Unknown error')
            }, status=500)
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@login_required
@require_POST
def execute_code_ajax(request):
    """AJAX endpoint for code execution."""
    try:
        data = json.loads(request.body)
        code = data.get('code', '')
        language = data.get('language', 'python')
        snippet_id = data.get('snippet_id')
        
        if not code:
            return JsonResponse({
                'success': False,
                'error': 'Code is required'
            }, status=400)
        
        # Execute code
        result = AIService.execute_code(code, language)
        
        # Update snippet if provided
        if snippet_id:
            try:
                snippet = CodeSnippet.objects.get(id=snippet_id, user=request.user)
                snippet.output = result.get('output', '') or result.get('error', '')
                snippet.is_executed = True
                snippet.save()
            except CodeSnippet.DoesNotExist:
                pass
        
        return JsonResponse(result)
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@login_required
@require_POST
def analyze_dataset_ajax(request):
    """AJAX endpoint for dataset analysis."""
    try:
        # Check API limits
        if not request.user.can_make_api_call():
            return JsonResponse({
                'success': False,
                'error': 'API call limit reached. Please upgrade your plan.'
            }, status=429)
        
        dataset_file = request.FILES.get('dataset')
        analysis_prompt = request.POST.get('prompt', '')
        
        if not dataset_file or not analysis_prompt:
            return JsonResponse({
                'success': False,
                'error': 'Dataset file and prompt are required'
            }, status=400)
        
        # Save uploaded file
        file_path = os.path.join(settings.MEDIA_ROOT, 'datasets', dataset_file.name)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        with open(file_path, 'wb+') as destination:
            for chunk in dataset_file.chunks():
                destination.write(chunk)
        
        # Analyze dataset
        result = AIService.analyze_dataset(file_path, analysis_prompt)
        
        if result['success']:
            # Save analysis
            analysis = DataAnalysis.objects.create(
                user=request.user,
                title=analysis_prompt[:100],
                dataset_file=f'datasets/{dataset_file.name}',
                analysis_prompt=analysis_prompt,
                analysis_result=result['analysis']
            )
            
            # Log usage
            UsageLog.objects.create(
                user=request.user,
                action='data_analysis',
                details=f"Dataset: {dataset_file.name}",
                tokens_used=result.get('tokens_used', 0),
                cost=result.get('tokens_used', 0) * 0.00002
            )
            
            # Increment API calls
            request.user.increment_api_calls()
            
            return JsonResponse({
                'success': True,
                'analysis': result['analysis'],
                'dataset_info': result.get('dataset_info'),
                'analysis_id': analysis.id
            })
        else:
            return JsonResponse({
                'success': False,
                'error': result.get('error', 'Unknown error')
            }, status=500)
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@login_required
@require_POST
def generate_document_ajax(request):
    """AJAX endpoint for document generation."""
    try:
        # Check API limits
        if not request.user.can_make_api_call():
            return JsonResponse({
                'success': False,
                'error': 'API call limit reached. Please upgrade your plan.'
            }, status=429)
        
        data = json.loads(request.body)
        prompt = data.get('prompt', '')
        document_type = data.get('document_type', 'word')
        title = data.get('title', 'Generated Document')
        
        if not prompt:
            return JsonResponse({
                'success': False,
                'error': 'Prompt is required'
            }, status=400)
        
        # Generate content using AI
        result = AIService.generate_document(prompt, document_type)
        
        if result['success']:
            content = result['content']
            
            # Generate document file
            file_extensions = {
                'word': '.docx',
                'presentation': '.pptx',
                'spreadsheet': '.xlsx'
            }
            
            filename = f"{title.replace(' ', '_')}_{request.user.id}{file_extensions.get(document_type, '.docx')}"
            file_path = os.path.join(settings.MEDIA_ROOT, 'generated_documents', filename)
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            # Create document based on type
            if document_type == 'word':
                DocumentGenerator.create_word_document(content, title, file_path)
            elif document_type == 'presentation':
                DocumentGenerator.create_presentation(content, title, file_path)
            elif document_type == 'spreadsheet':
                DocumentGenerator.create_spreadsheet(content, title, file_path)
            
            # Save document record
            doc = GeneratedDocument.objects.create(
                user=request.user,
                title=title,
                document_type=document_type,
                prompt=prompt,
                file=f'generated_documents/{filename}'
            )
            
            # Log usage
            UsageLog.objects.create(
                user=request.user,
                action='document_generation',
                details=f"Type: {document_type}",
                tokens_used=result.get('tokens_used', 0),
                cost=result.get('tokens_used', 0) * 0.00002
            )
            
            # Increment API calls
            request.user.increment_api_calls()
            
            return JsonResponse({
                'success': True,
                'content': content,
                'document_id': doc.id,
                'download_url': doc.file.url
            })
        else:
            return JsonResponse({
                'success': False,
                'error': result.get('error', 'Unknown error')
            }, status=500)
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@login_required
@require_POST
def research_topic_ajax(request):
    """AJAX endpoint for web research."""
    try:
        # Check API limits
        if not request.user.can_make_api_call():
            return JsonResponse({
                'success': False,
                'error': 'API call limit reached. Please upgrade your plan.'
            }, status=429)
        
        data = json.loads(request.body)
        query = data.get('query', '')
        
        if not query:
            return JsonResponse({
                'success': False,
                'error': 'Query is required'
            }, status=400)
        
        # Research topic
        result = AIService.research_topic(query)
        
        if result['success']:
            # Save research query
            research = ResearchQuery.objects.create(
                user=request.user,
                query=query,
                summary=result['summary'],
                sources=result.get('sources', [])
            )
            
            # Log usage
            UsageLog.objects.create(
                user=request.user,
                action='web_research',
                details=f"Query: {query[:100]}",
                tokens_used=result.get('tokens_used', 0),
                cost=result.get('tokens_used', 0) * 0.00002
            )
            
            # Increment API calls
            request.user.increment_api_calls()
            
            return JsonResponse({
                'success': True,
                'summary': result['summary'],
                'sources': result.get('sources', []),
                'research_id': research.id
            })
        else:
            return JsonResponse({
                'success': False,
                'error': result.get('error', 'Unknown error')
            }, status=500)
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@login_required
def code_snippets_list(request):
    """View to list user's code snippets."""
    snippets = CodeSnippet.objects.filter(user=request.user)
    context = {
        'snippets': snippets
    }
    return render(request, 'ai_tools/code_snippets.html', context)


@login_required
def data_analyses_list(request):
    """View to list user's data analyses."""
    analyses = DataAnalysis.objects.filter(user=request.user)
    context = {
        'analyses': analyses
    }
    return render(request, 'ai_tools/data_analyses.html', context)


@login_required
def documents_list(request):
    """View to list user's generated documents."""
    documents = GeneratedDocument.objects.filter(user=request.user)
    context = {
        'documents': documents
    }
    return render(request, 'ai_tools/documents.html', context)


@login_required
def research_list(request):
    """View to list user's research queries."""
    researches = ResearchQuery.objects.filter(user=request.user)
    context = {
        'researches': researches
    }
    return render(request, 'ai_tools/research.html', context)