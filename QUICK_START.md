# Quick Start Guide

## The Bug Fix

The error you encountered was due to an incompatibility between OpenAI SDK v1.12.0 and httpx v0.28.1. This has been fixed by updating to compatible versions:
- OpenAI: 1.12.0 → 1.55.3
- httpx: 0.28.1 → 0.27.2

Additionally, port 5000 was in use by macOS AirPlay, so the backend now runs on **port 5001**.

## Start the Backend

```bash
cd backend
source venv/bin/activate
python app.py
```

You should see:
```
Starting Gym Trainer API on port 5001
 * Running on http://127.0.0.1:5001
```

## Start the Frontend

In a new terminal:

```bash
cd GymTrainer
npx react-native run-ios
```

## Test the API

```bash
# Health check
curl http://localhost:5001/health

# Get workout recommendation
curl -X POST http://localhost:5001/api/workout/recommendation \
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

## Configuration

- **Backend Port**: 5001 (configured in `backend/.env`)
- **Frontend API URL**: `http://localhost:5001` (configured in `GymTrainer/src/services/api.ts`)
- **OpenAI Model**: gpt-4o-mini (cost-effective)

## Workflow

1. Open the app
2. Tap "Start Workout"
3. The app fetches AI recommendations from your Flask backend
4. Backend queries OpenAI with sample workout history
5. Recommendation displays on screen

## Troubleshooting

**"Address already in use" on port 5001**
- Change PORT in `backend/.env` to another port (e.g., 5002)
- Update API_BASE_URL in `GymTrainer/src/services/api.ts` to match

**"Could not connect to server"**
- Ensure backend is running: `python app.py`
- Check terminal for errors
- Verify API URL matches in both frontend and backend

**OpenAI API errors**
- Verify your API key is valid in `backend/.env`
- Check you have API credits at https://platform.openai.com/usage
