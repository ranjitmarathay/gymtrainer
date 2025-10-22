# Backend Deployment Guide

## Deploy FastAPI Backend to Railway (Recommended)

### Step 1: Push to GitHub

```bash
cd /Users/ranjitmarathay/code/gym_trainer
git init
git add .
git commit -m "Initial commit - Gym Trainer app"

# Create a repo on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/gym-trainer.git
git push -u origin main
```

### Step 2: Deploy to Railway

1. Go to https://railway.app
2. Click "Login" → Sign in with GitHub
3. Click "New Project"
4. Click "Deploy from GitHub repo"
5. Select your `gym-trainer` repository
6. Railway will automatically detect Python and start building

### Step 3: Configure Environment Variables

In Railway dashboard:
1. Click on your service
2. Click "Variables" tab
3. Add these variables:
   - `OPENAI_API_KEY` = `your-openai-key`
   - `SUPABASE_URL` = `https://mwdpgiwteyidmgxnwtqk.supabase.co`
   - `SUPABASE_KEY` = `eyJhbGci...` (your anon key)
   - `PORT` = `8000`

4. Click "Deploy" to restart with new variables

### Step 4: Get Your API URL

1. In Railway, click "Settings"
2. Under "Networking", click "Generate Domain"
3. Your API will be available at: `https://your-app.up.railway.app`

### Step 5: Update React Native App

Edit `GymTrainer/src/services/api.ts`:

```typescript
const API_BASE_URL = __DEV__
  ? 'http://localhost:5001'
  : 'https://your-app.up.railway.app';  // ← Your Railway URL
```

## Alternative: Deploy to Render

### Step 1: Push to GitHub (same as above)

### Step 2: Deploy to Render

1. Go to https://render.com
2. Sign up/Login
3. Click "New" → "Web Service"
4. Connect GitHub and select your repo
5. Settings:
   - **Name**: gym-trainer-api
   - **Root Directory**: `backend`
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python main.py`
6. Click "Create Web Service"

### Step 3: Add Environment Variables

In Render dashboard:
1. Click "Environment" tab
2. Add the same variables as Railway
3. Save changes (auto-deploys)

### Step 4: Get Your URL

Your API will be at: `https://gym-trainer-api.onrender.com`

## Alternative: Deploy to Fly.io

### Step 1: Install Fly CLI

```bash
brew install flyctl
flyctl auth login
```

### Step 2: Create Fly App

```bash
cd backend
flyctl launch
# Answer prompts:
# - App name: gym-trainer-api
# - Region: Choose closest to you
# - Database: No (we're using Supabase)
# - Deploy now: No
```

### Step 3: Set Environment Variables

```bash
flyctl secrets set OPENAI_API_KEY=your-key
flyctl secrets set SUPABASE_URL=your-supabase-url
flyctl secrets set SUPABASE_KEY=your-supabase-key
```

### Step 4: Deploy

```bash
flyctl deploy
```

Your API will be at: `https://gym-trainer-api.fly.dev`

## Testing Your Deployed API

```bash
# Health check
curl https://your-deployed-url.com/health

# Test signup
curl -X POST https://your-deployed-url.com/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123",
    "name": "Test User"
  }'
```

## View API Documentation

Visit: `https://your-deployed-url.com/docs`

FastAPI automatically generates interactive API docs!

## Cost Comparison

| Service | Free Tier | Pros |
|---------|-----------|------|
| **Railway** | $5 credit/month | Easiest setup, auto-deploy from Git |
| **Render** | 750 hrs/month | Simple, good free tier |
| **Fly.io** | 3 VMs free | More control, good performance |

## Recommended: Railway

For this project, **Railway is the easiest**:
- No credit card required for free tier
- Automatic deploys on git push
- Simple environment variable management
- Good free tier for development

## After Deployment

1. Update React Native API URL in `src/services/api.ts`
2. Test signup/login from the app
3. Test workout recommendations
4. Monitor logs in Railway/Render/Fly dashboard

## Troubleshooting

**"Module not found"**
- Check that `requirements.txt` is in the backend folder
- Verify build command includes `pip install -r requirements.txt`

**"Connection refused"**
- Check environment variables are set correctly
- Verify Supabase URL and keys are correct
- Check logs in the hosting dashboard

**"Timeout"**
- Free tiers may sleep after inactivity
- First request might be slow (30s+)
- Subsequent requests will be fast
