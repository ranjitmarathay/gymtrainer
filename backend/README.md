# Gym Trainer Backend API

Flask-based REST API that provides workout and nutrition recommendations using OpenAI.

## Setup

### 1. Create Virtual Environment

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=sk-your-actual-api-key-here
FLASK_ENV=development
PORT=5000
```

### 4. Run the Server

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Health Check

```
GET /health
```

Response:
```json
{
  "status": "healthy",
  "message": "Gym Trainer API is running"
}
```

### Get Workout Recommendation

```
POST /api/workout/recommendation
Content-Type: application/json
```

Request body:
```json
{
  "history": [
    {
      "workout": "legs",
      "nutrition": "mendocino farms salad",
      "sleep": "6 hours"
    },
    {
      "workout": "biceps, back",
      "nutrition": "cava bowl",
      "sleep": "7 hours"
    },
    {
      "workout": "triceps, chest",
      "nutrition": "sweet green",
      "sleep": "5 hours"
    }
  ]
}
```

Response:
```json
{
  "recommendation": "Based on your recent training...",
  "status": "success"
}
```

### Get Nutrition Recommendation

```
POST /api/nutrition/recommendation
Content-Type: application/json
```

Same request format as workout endpoint.

### Generate Suggested Questions

```
POST /api/questions/generate
Content-Type: application/json
```

Request body:
```json
{
  "history": [...]
}
```

Response:
```json
{
  "questions": [
    "What should I work out today?",
    "What should I eat for recovery?"
  ],
  "status": "success"
}
```

## Testing with curl

```bash
# Health check
curl http://localhost:5000/health

# Get workout recommendation
curl -X POST http://localhost:5000/api/workout/recommendation \
  -H "Content-Type: application/json" \
  -d '{
    "history": [
      {
        "workout": "legs",
        "nutrition": "salad",
        "sleep": "7 hours"
      }
    ]
  }'
```

## Project Structure

```
backend/
├── api/
│   └── openai_service.py    # OpenAI integration
├── app.py                   # Flask app and routes
├── requirements.txt         # Python dependencies
├── .env.example            # Environment template
└── README.md
```

## Development

The server runs with auto-reload enabled in development mode. Any changes to Python files will automatically restart the server.

## Error Handling

All endpoints return appropriate HTTP status codes:
- `200`: Success
- `400`: Bad request (missing/invalid data)
- `500`: Server error

Error response format:
```json
{
  "error": "Error message",
  "status": "error"
}
```
