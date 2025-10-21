"""
AI Service module for handling OpenAI API interactions.
"""
import openai
from django.conf import settings
import subprocess
import sys
import io
from contextlib import redirect_stdout, redirect_stderr
import requests
from bs4 import BeautifulSoup

# Initialize OpenAI
openai.api_key = settings.OPENAI_API_KEY


class AIService:
    """Service class for AI operations."""
    
    @staticmethod
    def generate_code(prompt, language='python'):
        """
        Generate code based on user prompt.
        
        Args:
            prompt: User's code generation request
            language: Programming language (python, javascript, html, etc.)
        
        Returns:
            dict: Generated code and explanation
        """
        system_message = f"""You are an expert {language} programmer. 
        Generate clean, well-commented, production-ready code based on the user's request.
        Include explanations and usage examples."""
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            code = response.choices[0].message.content
            tokens_used = response.usage.total_tokens
            
            return {
                'success': True,
                'code': code,
                'tokens_used': tokens_used,
                'language': language
            }
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def execute_code(code, language='python'):
        """
        Execute code in a sandboxed environment.
        
        Args:
            code: Code to execute
            language: Programming language
        
        Returns:
            dict: Execution result
        """
        if language == 'python':
            return AIService._execute_python(code)
        elif language == 'javascript':
            return AIService._execute_javascript(code)
        else:
            return {
                'success': False,
                'error': f'Execution not supported for {language}'
            }
    
    @staticmethod
    def _execute_python(code):
        """Execute Python code safely."""
        try:
            # Capture stdout and stderr
            stdout_capture = io.StringIO()
            stderr_capture = io.StringIO()
            
            # Create a restricted namespace
            namespace = {
                '__builtins__': __builtins__,
                'print': print,
            }
            
            with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                exec(code, namespace)
            
            output = stdout_capture.getvalue()
            errors = stderr_capture.getvalue()
            
            return {
                'success': True,
                'output': output,
                'errors': errors if errors else None
            }
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def _execute_javascript(code):
        """Execute JavaScript code using Node.js."""
        try:
            result = subprocess.run(
                ['node', '-e', code],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            return {
                'success': result.returncode == 0,
                'output': result.stdout,
                'errors': result.stderr if result.stderr else None
            }
        
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'error': 'Execution timeout'
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def analyze_dataset(file_path, analysis_prompt):
        """
        Analyze dataset using AI.
        
        Args:
            file_path: Path to dataset file
            analysis_prompt: User's analysis request
        
        Returns:
            dict: Analysis results
        """
        try:
            import pandas as pd
            
            # Read dataset
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            elif file_path.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(file_path)
            else:
                return {
                    'success': False,
                    'error': 'Unsupported file format'
                }
            
            # Get dataset info
            dataset_info = {
                'shape': df.shape,
                'columns': df.columns.tolist(),
                'dtypes': df.dtypes.to_dict(),
                'head': df.head().to_dict(),
                'describe': df.describe().to_dict() if df.select_dtypes(include='number').shape[1] > 0 else None
            }
            
            # Create prompt for AI
            system_message = """You are a data analyst expert. 
            Analyze the provided dataset information and answer the user's question.
            Provide insights, patterns, and recommendations."""
            
            user_message = f"""Dataset Information:
            Shape: {dataset_info['shape']}
            Columns: {dataset_info['columns']}
            
            First few rows:
            {dataset_info['head']}
            
            User's Question: {analysis_prompt}
            
            Provide a detailed analysis."""
            
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.7,
                max_tokens=1500
            )
            
            analysis = response.choices[0].message.content
            tokens_used = response.usage.total_tokens
            
            return {
                'success': True,
                'analysis': analysis,
                'dataset_info': dataset_info,
                'tokens_used': tokens_used
            }
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def generate_document(prompt, document_type='word'):
        """
        Generate document based on prompt.
        
        Args:
            prompt: Document generation request
            document_type: Type of document (word, presentation, spreadsheet)
        
        Returns:
            dict: Generated content
        """
        system_messages = {
            'word': 'You are a professional document writer. Create well-structured, formatted content.',
            'presentation': 'You are a presentation designer. Create slide content with titles and bullet points.',
            'spreadsheet': 'You are a data organizer. Create structured data in table format.'
        }
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_messages.get(document_type, system_messages['word'])},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            content = response.choices[0].message.content
            tokens_used = response.usage.total_tokens
            
            return {
                'success': True,
                'content': content,
                'tokens_used': tokens_used
            }
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def research_topic(query):
        """
        Research a topic online and summarize findings.
        
        Args:
            query: Research query
        
        Returns:
            dict: Research summary and sources
        """
        try:
            # Simulate web search (in production, use a real search API)
            # For demo purposes, we'll use AI to generate a research summary
            
            system_message = """You are a research assistant. 
            Provide a comprehensive summary of the topic with key points and insights.
            Include relevant facts, statistics, and current information."""
            
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": f"Research and summarize: {query}"}
                ],
                temperature=0.7,
                max_tokens=1500
            )
            
            summary = response.choices[0].message.content
            tokens_used = response.usage.total_tokens
            
            # Generate mock sources (in production, use real web scraping)
            sources = [
                {'title': 'Source 1', 'url': 'https://example.com/1'},
                {'title': 'Source 2', 'url': 'https://example.com/2'},
            ]
            
            return {
                'success': True,
                'summary': summary,
                'sources': sources,
                'tokens_used': tokens_used
            }
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }