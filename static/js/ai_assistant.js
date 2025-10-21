// AI Assistant JavaScript - AJAX functionality

$(document).ready(function() {
    
    // Code Generation
    $('#codeGenerationForm').on('submit', function(e) {
        e.preventDefault();
        
        const prompt = $('#codePrompt').val();
        const language = $('#codeLanguage').val();
        
        // Show loading
        hideElement('codeEmpty');
        hideElement('codeResult');
        showLoading('codeLoading');
        
        // Make AJAX request
        $.ajax({
            url: '/ai/generate-code/',
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({
                prompt: prompt,
                language: language
            }),
            success: function(response) {
                hideLoading('codeLoading');
                
                if (response.success) {
                    // Display generated code
                    $('#generatedCode').text(response.code);
                    $('#generatedCode').attr('class', `language-${response.language}`);
                    showElement('codeResult');
                    
                    // Store snippet ID for execution
                    $('#executeCodeBtn').data('snippet-id', response.snippet_id);
                    $('#executeCodeBtn').data('code', response.code);
                    $('#executeCodeBtn').data('language', response.language);
                    
                    showSuccess('Code generated successfully!');
                } else {
                    showError(response.error || 'Failed to generate code');
                    showElement('codeEmpty');
                }
            },
            error: function(xhr) {
                hideLoading('codeLoading');
                showElement('codeEmpty');
                
                const response = xhr.responseJSON;
                showError(response?.error || 'An error occurred');
            }
        });
    });
    
    // Execute Code
    $('#executeCodeBtn').on('click', function() {
        const code = $(this).data('code');
        const language = $(this).data('language');
        const snippetId = $(this).data('snippet-id');
        
        $(this).prop('disabled', true).html('<span class="spinner-border spinner-border-sm"></span> Executing...');
        
        $.ajax({
            url: '/ai/execute-code/',
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({
                code: code,
                language: language,
                snippet_id: snippetId
            }),
            success: function(response) {
                $('#executeCodeBtn').prop('disabled', false).html('<i class="bi bi-play-fill"></i> Execute');
                
                if (response.success) {
                    $('#executionOutput').text(response.output || 'Code executed successfully with no output');
                    showElement('codeOutput');
                    showSuccess('Code executed successfully!');
                } else {
                    $('#executionOutput').text(response.error || 'Execution failed');
                    showElement('codeOutput');
                    showError('Execution failed');
                }
            },
            error: function(xhr) {
                $('#executeCodeBtn').prop('disabled', false).html('<i class="bi bi-play-fill"></i> Execute');
                showError('Failed to execute code');
            }
        });
    });
    
    // Copy Code
    $('#copyCodeBtn').on('click', function() {
        const code = $('#generatedCode').text();
        copyToClipboard(code);
    });
    
    // Data Analysis
    $('#dataAnalysisForm').on('submit', function(e) {
        e.preventDefault();
        
        const formData = new FormData();
        formData.append('dataset', $('#datasetFile')[0].files[0]);
        formData.append('prompt', $('#analysisPrompt').val());
        
        // Show loading
        hideElement('analysisEmpty');
        hideElement('analysisResult');
        showLoading('analysisLoading');
        
        $.ajax({
            url: '/ai/analyze-dataset/',
            method: 'POST',
            data: formData,
            processData: false,
            contentType: false,
            success: function(response) {
                hideLoading('analysisLoading');
                
                if (response.success) {
                    // Display analysis
                    const analysisHtml = `
                        <div class="analysis-content">
                            <h6>Analysis Results:</h6>
                            <div class="bg-light p-3 rounded">
                                ${response.analysis.replace(/\n/g, '<br>')}
                            </div>
                        </div>
                    `;
                    $('#analysisContent').html(analysisHtml);
                    showElement('analysisResult');
                    showSuccess('Dataset analyzed successfully!');
                } else {
                    showError(response.error || 'Failed to analyze dataset');
                    showElement('analysisEmpty');
                }
            },
            error: function(xhr) {
                hideLoading('analysisLoading');
                showElement('analysisEmpty');
                
                const response = xhr.responseJSON;
                showError(response?.error || 'An error occurred');
            }
        });
    });
    
    // Document Generation
    $('#documentGenerationForm').on('submit', function(e) {
        e.preventDefault();
        
        const prompt = $('#documentPrompt').val();
        const documentType = $('#documentType').val();
        const title = $('#documentTitle').val();
        
        // Show loading
        hideElement('documentEmpty');
        hideElement('documentResult');
        showLoading('documentLoading');
        
        $.ajax({
            url: '/ai/generate-document/',
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({
                prompt: prompt,
                document_type: documentType,
                title: title
            }),
            success: function(response) {
                hideLoading('documentLoading');
                
                if (response.success) {
                    // Display document preview
                    const contentHtml = `
                        <div class="document-preview">
                            <h6>Document Preview:</h6>
                            <div class="bg-light p-3 rounded" style="max-height: 300px; overflow-y: auto;">
                                ${response.content.replace(/\n/g, '<br>')}
                            </div>
                        </div>
                    `;
                    $('#documentContent').html(contentHtml);
                    $('#downloadDocBtn').attr('href', response.download_url);
                    showElement('documentResult');
                    showSuccess('Document generated successfully!');
                } else {
                    showError(response.error || 'Failed to generate document');
                    showElement('documentEmpty');
                }
            },
            error: function(xhr) {
                hideLoading('documentLoading');
                showElement('documentEmpty');
                
                const response = xhr.responseJSON;
                showError(response?.error || 'An error occurred');
            }
        });
    });
    
    // Web Research
    $('#researchForm').on('submit', function(e) {
        e.preventDefault();
        
        const query = $('#researchQuery').val();
        
        // Show loading
        hideElement('researchEmpty');
        hideElement('researchResult');
        showLoading('researchLoading');
        
        $.ajax({
            url: '/ai/research-topic/',
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({
                query: query
            }),
            success: function(response) {
                hideLoading('researchLoading');
                
                if (response.success) {
                    // Display research summary
                    const summaryHtml = `
                        <div class="research-summary">
                            <h6>Summary:</h6>
                            <div class="bg-light p-3 rounded">
                                ${response.summary.replace(/\n/g, '<br>')}
                            </div>
                        </div>
                    `;
                    $('#researchSummary').html(summaryHtml);
                    
                    // Display sources
                    if (response.sources && response.sources.length > 0) {
                        let sourcesHtml = '<h6>Sources:</h6><ul class="list-group">';
                        response.sources.forEach(source => {
                            sourcesHtml += `
                                <li class="list-group-item">
                                    <a href="${source.url}" target="_blank">${source.title}</a>
                                </li>
                            `;
                        });
                        sourcesHtml += '</ul>';
                        $('#researchSources').html(sourcesHtml);
                    }
                    
                    showElement('researchResult');
                    showSuccess('Research completed successfully!');
                } else {
                    showError(response.error || 'Failed to research topic');
                    showElement('researchEmpty');
                }
            },
            error: function(xhr) {
                hideLoading('researchLoading');
                showElement('researchEmpty');
                
                const response = xhr.responseJSON;
                showError(response?.error || 'An error occurred');
            }
        });
    });
});