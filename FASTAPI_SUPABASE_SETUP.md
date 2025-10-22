# FastAPI + Supabase Setup Guide

Complete guide to set up the Gym Trainer backend with FastAPI and Supabase.

## What's Changed

✅ **Flask → FastAPI**: Modern async Python framework
✅ **Added Supabase**: PostgreSQL database for storing user data
✅ **Auto-generated API docs**: Available at `/docs`
✅ **Better type safety**: Pydantic models for validation
✅ **Database persistence**: Store user history and recommendations

## Architecture

```
React Native App
    ↓
FastAPI Backend (Port 5001)
    ├── OpenAI API (AI recommendations)
    └── Supabase (PostgreSQL database)
```

## Step 1: Set Up Supabase

### Create a Supabase Project

1. Go to [https://supabase.com](https://supabase.com)
2. Click "Start your project"
3. Create a new project (free tier is fine)
4. Wait for database to provision (~2 minutes)

### Run the Database Schema

1. In your Supabase dashboard, go to **SQL Editor**
2. Click "New query"
3. Copy the contents of `backend/supabase_schema.sql`
4. Paste and click "Run"

This creates:
- `users` table - User profiles
- `user_history` table - Workout/nutrition/sleep history
- `recommendations` table - AI-generated recommendations
- Indexes and Row Level Security policies

### Get Your Supabase Credentials

1. Go to **Project Settings** → **API**
2. Copy:
   - **Project URL** (e.g., `https://xxxxx.supabase.co`)
   - **anon/public key** (the long key under "Project API keys")

## Step 2: Update Backend Configuration

### Install New Dependencies

```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

This installs:
- `fastapi` - Modern web framework
- `uvicorn` - ASGI server
- `supabase` - Supabase Python client
- `pydantic` - Data validation

### Configure Environment Variables

Edit `backend/.env`:

```bash
OPENAI_API_KEY=sk-proj-your-key-here
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-supabase-anon-key
PORT=5001
```

Replace:
- `SUPABASE_URL` with your Project URL
- `SUPABASE_KEY` with your anon/public key

## Step 3: Start the FastAPI Server

```bash
cd backend
source venv/bin/activate
python main.py
```

You should see:
```
Starting Gym Trainer API on port 5001
API Documentation: http://localhost:5001/docs
INFO:     Uvicorn running on http://0.0.0.0:5001
```

## Step 4: Test the API

### View Interactive Docs

Open [http://localhost:5001/docs](http://localhost:5001/docs)

FastAPI automatically generates:
- Interactive API documentation
- Try-it-out feature for all endpoints
- Request/response schemas

### Test Health Endpoint

```bash
curl http://localhost:5001/health
```

Expected response:
```json
{
  "status": "healthy",
  "message": "Gym Trainer API is running"
}
```

### Test Workout Recommendation

```bash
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

## New API Endpoints

### Core Endpoints (Same as Before)

- `GET /health` - Health check
- `POST /api/workout/recommendation` - Get AI workout recommendations
- `POST /api/nutrition/recommendation` - Get AI nutrition recommendations

### New Supabase Endpoints

- `POST /api/history/save` - Save user workout history
- `GET /api/history/{user_id}` - Get user workout history
- `GET /api/recommendations/{user_id}` - Get past recommendations

### Example: Save User History

```bash
curl -X POST http://localhost:5001/api/history/save \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "test-user-123",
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
      }
    ]
  }'
```

### Example: Get User History

```bash
curl http://localhost:5001/api/history/test-user-123
```

### Example: Get Recommendations with User ID

```bash
curl -X POST http://localhost:5001/api/workout/recommendation \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "test-user-123",
    "history": [
      {
        "workout": "legs",
        "nutrition": "salad",
        "sleep": "7 hours"
      }
    ]
  }'
```

When `user_id` is provided, the recommendation is automatically saved to Supabase!

## React Native Integration

The React Native app doesn't need any changes for basic functionality. However, you can now:

### Option 1: Use Sample Data (Current Setup)
Works as-is, no user authentication needed.

### Option 2: Add User IDs (Future Enhancement)
Update the API calls to include a `user_id`:

```typescript
const response = await apiService.getWorkoutRecommendation({
  history: sampleUserHistory,
  user_id: 'user-123' // Add this
});
```

### Option 3: Full Authentication (Advanced)
Integrate Supabase Auth in React Native for real user accounts.

## Database Schema

### users
```sql
- id (UUID)
- user_id (TEXT, unique)
- email (TEXT)
- name (TEXT)
- created_at (TIMESTAMP)
```

### user_history
```sql
- id (UUID)
- user_id (TEXT, foreign key)
- history (JSONB) -- Array of workout days
- updated_at (TIMESTAMP)
```

### recommendations
```sql
- id (UUID)
- user_id (TEXT, foreign key)
- recommendation_type (TEXT) -- 'workout' or 'nutrition'
- recommendation (TEXT) -- AI-generated text
- history_snapshot (JSONB) -- History used for this recommendation
- created_at (TIMESTAMP)
```

## Benefits of FastAPI + Supabase

✅ **Async Performance**: FastAPI handles concurrent requests efficiently
✅ **Auto Documentation**: Interactive API docs at `/docs`
✅ **Type Safety**: Pydantic validates all requests/responses
✅ **Database Persistence**: User data saved in Supabase PostgreSQL
✅ **Scalable**: Supabase handles millions of rows
✅ **Row Level Security**: Built-in security policies
✅ **Real-time Ready**: Supabase supports real-time subscriptions

## Troubleshooting

### "SUPABASE_URL and SUPABASE_KEY must be set"
- Check `.env` file has correct Supabase credentials
- Make sure you copied from Project Settings → API in Supabase dashboard

### "Table 'user_history' does not exist"
- Run the SQL schema in Supabase SQL Editor
- Check for any errors in the SQL execution

### FastAPI not starting
- Make sure old Flask server is stopped
- Check port 5001 is available: `lsof -ti:5001`

### Can't connect from React Native
- Backend must be running: `python main.py`
- Check iOS simulator can reach localhost:5001

## Next Steps

1. **Add Authentication**
   - Integrate Supabase Auth in React Native
   - Use real user IDs instead of test IDs

2. **Enhance Features**
   - Add endpoint to log daily workouts
   - Add charts/analytics
   - Add social features (friends, leaderboards)

3. **Deploy**
   - Deploy FastAPI to Railway, Fly.io, or Render
   - Supabase is already cloud-hosted
   - Update React Native API URL to production

## Resources

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Supabase Docs](https://supabase.com/docs)
- [Supabase Python Client](https://supabase.com/docs/reference/python/introduction)
