# API Documentation

Complete API reference for the Django SaaS Platform.

## Base URL

- Development: `http://localhost:8000`
- Production: `https://your-app.onrender.com`

## Authentication

All API endpoints require authentication. Users must be logged in to access the API.

### Authentication Methods

1. **Session Authentication** (Default)
   - Login via `/accounts/login/`
   - Session cookie automatically included

2. **CSRF Protection**
   - All POST requests require CSRF token
   - Token included in forms automatically
   - For AJAX: Include `X-CSRFToken` header

## API Endpoints

### AI Tools API

#### 1. Generate Code

Generate code based on natural language prompt.

**Endpoint:** `POST /ai/generate-code/`

**Request Body:**
```json
{
    "prompt": "Create a function to calculate fibonacci numbers",
    "language": "python"
}
```

**Parameters:**
- `prompt` (string, required): Description of code to generate
- `language` (string, required): Programming language
  - Options: `python`, `javascript`, `html`, `css`, `sql`, `java`

**Response (Success):**
```json
{
    "success": true,
    "code": "def fibonacci(n):\n    if n <= 1:\n        return n\n    return fibonacci(n-1) + fibonacci(n-2)",
    "snippet_id": 123,
    "language": "python"
}
```

**Response (Error):**
```json
{
    "success": false,
    "error": "API call limit reached. Please upgrade your plan."
}
```

**Status Codes:**
- `200`: Success
- `400`: Bad request (missing parameters)
- `429`: Rate limit exceeded
- `500`: Server error

---

#### 2. Execute Code

Execute generated or custom code.

**Endpoint:** `POST /ai/execute-code/`

**Request Body:**
```json
{
    "code": "print('Hello, World!')",
    "language": "python",
    "snippet_id": 123
}
```

**Parameters:**
- `code` (string, required): Code to execute
- `language` (string, required): Programming language
- `snippet_id` (integer, optional): ID of saved snippet

**Response (Success):**
```json
{
    "success": true,
    "output": "Hello, World!\n",
    "errors": null
}
```

**Response (Error):**
```json
{
    "success": false,
    "error": "SyntaxError: invalid syntax"
}
```

**Supported Languages:**
- Python (full support)
- JavaScript (via Node.js)

---

#### 3. Analyze Dataset

Analyze CSV or Excel files with AI.

**Endpoint:** `POST /ai/analyze-dataset/`

**Request:** Multipart form data

**Parameters:**
- `dataset` (file, required): CSV or Excel file
- `prompt` (string, required): Analysis question

**Example:**
```javascript
const formData = new FormData();
formData.append('dataset', fileInput.files[0]);
formData.append('prompt', 'Find correlations between columns');

fetch('/ai/analyze-dataset/', {
    method: 'POST',
    body: formData,
    headers: {
        'X-CSRFToken': csrfToken
    }
});
```

**Response (Success):**
```json
{
    "success": true,
    "analysis": "The dataset shows strong correlation between...",
    "dataset_info": {
        "shape": [100, 5],
        "columns": ["col1", "col2", "col3"],
        "head": {...}
    },
    "analysis_id": 456
}
```

**File Requirements:**
- Max size: 10MB
- Formats: `.csv`, `.xlsx`, `.xls`

---

#### 4. Generate Document

Generate Word, PowerPoint, or Excel documents.

**Endpoint:** `POST /ai/generate-document/`

**Request Body:**
```json
{
    "prompt": "Create a marketing strategy document",
    "document_type": "word",
    "title": "Marketing Strategy 2024"
}
```

**Parameters:**
- `prompt` (string, required): Document content description
- `document_type` (string, required): Type of document
  - Options: `word`, `presentation`, `spreadsheet`
- `title` (string, required): Document title

**Response (Success):**
```json
{
    "success": true,
    "content": "# Marketing Strategy 2024\n\n## Executive Summary...",
    "document_id": 789,
    "download_url": "/media/generated_documents/Marketing_Strategy_2024.docx"
}
```

**Document Types:**
- `word`: Microsoft Word (.docx)
- `presentation`: PowerPoint (.pptx)
- `spreadsheet`: Excel (.xlsx)

---

#### 5. Research Topic

Research and summarize topics using AI.

**Endpoint:** `POST /ai/research-topic/`

**Request Body:**
```json
{
    "query": "Latest trends in artificial intelligence"
}
```

**Parameters:**
- `query` (string, required): Research topic or question

**Response (Success):**
```json
{
    "success": true,
    "summary": "Artificial intelligence is rapidly evolving...",
    "sources": [
        {
            "title": "AI Trends 2024",
            "url": "https://example.com/ai-trends"
        }
    ],
    "research_id": 101
}
```

---

### Payment API

#### 1. View Pricing

Get available pricing plans.

**Endpoint:** `GET /payments/pricing/`

**Response:** HTML page with pricing information

---

#### 2. Create Checkout Session

Create Stripe checkout session for subscription.

**Endpoint:** `POST /payments/create-checkout-session/`

**Request Body:**
```json
{
    "price_id": "price_1234567890"
}
```

**Parameters:**
- `price_id` (string, required): Stripe price ID

**Response (Success):**
```json
{
    "sessionId": "cs_test_1234567890"
}
```

**Usage:**
```javascript
const response = await fetch('/payments/create-checkout-session/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': csrfToken
    },
    body: JSON.stringify({ price_id: priceId })
});

const data = await response.json();
stripe.redirectToCheckout({ sessionId: data.sessionId });
```

---

#### 3. Cancel Subscription

Cancel user's active subscription.

**Endpoint:** `POST /payments/cancel-subscription/`

**Response:** Redirect to settings page with success message

---

#### 4. Stripe Webhook

Handle Stripe webhook events.

**Endpoint:** `POST /payments/webhook/`

**Headers:**
- `Stripe-Signature`: Webhook signature

**Events Handled:**
- `checkout.session.completed`
- `customer.subscription.updated`
- `customer.subscription.deleted`
- `invoice.payment_succeeded`
- `invoice.payment_failed`

---

#### 5. Billing History

View payment history.

**Endpoint:** `GET /payments/billing-history/`

**Response:** HTML page with payment history

---

#### 6. Usage Statistics

View API usage statistics.

**Endpoint:** `GET /payments/usage-stats/`

**Response:** HTML page with usage statistics

---

### User API

#### 1. Profile

View and update user profile.

**Endpoint:** `GET/POST /users/profile/`

**GET Response:** HTML form with user data

**POST Parameters:**
- `first_name` (string)
- `last_name` (string)
- `phone_number` (string)
- `company` (string)
- `avatar` (file)
- `bio` (text)

---

#### 2. Settings

View account settings.

**Endpoint:** `GET /users/settings/`

**Response:** HTML page with account settings

---

## Rate Limiting

API calls are limited based on subscription tier:

| Tier | Calls/Month | Rate Limit |
|------|-------------|------------|
| Free | 10 | 1/minute |
| Basic | 100 | 10/minute |
| Pro | 1,000 | 50/minute |
| Enterprise | 10,000 | 100/minute |

**Rate Limit Headers:**
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1640995200
```

## Error Handling

### Error Response Format

```json
{
    "success": false,
    "error": "Error message here",
    "code": "ERROR_CODE"
}
```

### Common Error Codes

| Code | Status | Description |
|------|--------|-------------|
| `INVALID_REQUEST` | 400 | Missing or invalid parameters |
| `UNAUTHORIZED` | 401 | Authentication required |
| `FORBIDDEN` | 403 | Insufficient permissions |
| `NOT_FOUND` | 404 | Resource not found |
| `RATE_LIMIT_EXCEEDED` | 429 | Too many requests |
| `SERVER_ERROR` | 500 | Internal server error |

## AJAX Examples

### Using jQuery

```javascript
$.ajax({
    url: '/ai/generate-code/',
    method: 'POST',
    contentType: 'application/json',
    data: JSON.stringify({
        prompt: 'Create a hello world function',
        language: 'python'
    }),
    headers: {
        'X-CSRFToken': csrfToken
    },
    success: function(response) {
        console.log(response.code);
    },
    error: function(xhr) {
        console.error(xhr.responseJSON.error);
    }
});
```

### Using Fetch API

```javascript
async function generateCode(prompt, language) {
    try {
        const response = await fetch('/ai/generate-code/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify({ prompt, language })
        });
        
        const data = await response.json();
        
        if (data.success) {
            return data.code;
        } else {
            throw new Error(data.error);
        }
    } catch (error) {
        console.error('Error:', error);
        throw error;
    }
}
```

### Using Axios

```javascript
axios.post('/ai/generate-code/', {
    prompt: 'Create a hello world function',
    language: 'python'
}, {
    headers: {
        'X-CSRFToken': csrfToken
    }
})
.then(response => {
    console.log(response.data.code);
})
.catch(error => {
    console.error(error.response.data.error);
});
```

## Webhooks

### Stripe Webhooks

Configure webhook endpoint in Stripe Dashboard:

**URL:** `https://your-domain.com/payments/webhook/`

**Events:**
- `checkout.session.completed`
- `customer.subscription.updated`
- `customer.subscription.deleted`
- `invoice.payment_succeeded`
- `invoice.payment_failed`

**Signature Verification:**
Webhooks are automatically verified using `STRIPE_WEBHOOK_SECRET`.

## Best Practices

1. **Always handle errors gracefully**
   ```javascript
   try {
       const result = await apiCall();
   } catch (error) {
       showErrorMessage(error.message);
   }
   ```

2. **Check rate limits before making requests**
   ```javascript
   if (remainingCalls > 0) {
       await makeApiCall();
   }
   ```

3. **Use appropriate HTTP methods**
   - GET: Retrieve data
   - POST: Create/update data
   - DELETE: Remove data

4. **Include CSRF token in all POST requests**

5. **Validate input on client side before API call**

6. **Show loading states during API calls**

7. **Cache responses when appropriate**

## Testing

### Test with cURL

```bash
# Generate code
curl -X POST http://localhost:8000/ai/generate-code/ \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: your-csrf-token" \
  -d '{"prompt": "Hello world function", "language": "python"}' \
  --cookie "sessionid=your-session-id"
```

### Test with Postman

1. Import collection
2. Set environment variables
3. Add authentication cookies
4. Test endpoints

## Support

For API support:
- Documentation: This file
- Issues: GitHub Issues
- Email: iyanuolalegan1@gmail.com

## Changelog

### v1.0.0 
- Initial API release
- Code generation endpoint
- Data analysis endpoint
- Document generation endpoint
- Research endpoint
- Payment endpoints