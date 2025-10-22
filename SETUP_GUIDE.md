# Gym Trainer - Complete Setup Guide

Full-stack gym trainer application with React Native frontend and Python Flask backend using OpenAI API.

## Project Structure

```
gym_trainer/
├── backend/                    # Python Flask API
│   ├── api/
│   │   └── openai_service.py   # OpenAI integration
│   ├── app.py                  # Flask server
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example           # Environment template
│   └── README.md
│
├── GymTrainer/                # React Native app
│   ├── src/
│   │   ├── navigation/        # React Navigation setup
│   │   ├── screens/           # App screens
│   │   ├── services/          # API service layer
│   │   ├── types/             # TypeScript types
│   │   └── components/        # Reusable components
│   ├── ios/                   # iOS native code
│   ├── android/               # Android native code
│   └── package.json
│
└── plan.txt                   # Project plan
```

## Backend Setup

### 1. Navigate to Backend Directory

```bash
cd backend
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` file and add your OpenAI API key:

```bash
OPENAI_API_KEY=sk-your-actual-openai-api-key
FLASK_ENV=development
PORT=5000
```

**Get OpenAI API Key:**
1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Copy and paste it into your `.env` file

### 5. Start the Backend Server

```bash
python app.py
```

You should see:
```
Starting Gym Trainer API on port 5000
 * Running on http://0.0.0.0:5000
```

### 6. Test the Backend

In a new terminal:

```bash
# Health check
curl http://localhost:5000/health

# Test workout recommendation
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

## Frontend Setup

### 1. Navigate to App Directory

```bash
cd GymTrainer
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Configure API URL

The API URL is already configured in `src/services/api.ts`:

- **iOS Simulator**: `http://localhost:5000` (default)
- **Android Emulator**: Change to `http://10.0.2.2:5000`
- **Physical Device**: Change to `http://YOUR_COMPUTER_IP:5000`

To find your computer's IP:
```bash
# macOS/Linux
ifconfig | grep "inet "

# Windows
ipconfig
```

### 4. iOS Setup

```bash
cd ios
bundle install
bundle exec pod install
cd ..
```

### 5. Run the App

**iOS:**
```bash
npx react-native run-ios
```

**Android:**
```bash
npx react-native run-android
```

## Usage Flow

1. **Start Backend**: Make sure Flask server is running on `http://localhost:5000`
2. **Start Frontend**: Launch the React Native app
3. **Navigate**: Tap "Start Workout" on the home screen
4. **View Recommendation**: The app will fetch an AI-generated workout recommendation based on sample history

## API Endpoints

### Health Check
```
GET /health
```

### Get Workout Recommendation
```
POST /api/workout/recommendation
Content-Type: application/json

{
  "history": [
    {
      "workout": "legs",
      "nutrition": "salad",
      "sleep": "7 hours"
    }
  ]
}
```

### Get Nutrition Recommendation
```
POST /api/nutrition/recommendation
Content-Type: application/json

{
  "history": [...]
}
```

### Generate Questions
```
POST /api/questions/generate
Content-Type: application/json

{
  "history": [...]
}
```

## Troubleshooting

### Backend Issues

**"OpenAI API error"**
- Check that your API key is valid in `.env`
- Verify you have API credits in your OpenAI account

**"Address already in use"**
- Another process is using port 5000
- Kill the process: `lsof -ti:5000 | xargs kill -9`
- Or change the port in `.env`

### Frontend Issues

**"Could not connect to the server"**
- Make sure backend is running
- Check API_BASE_URL in `src/services/api.ts`
- For Android emulator, use `http://10.0.2.2:5000`
- For physical device, use your computer's IP address

**"Cannot find module"**
- Run `npm install` again
- Clear cache: `npm start -- --reset-cache`

**iOS build fails**
- Try: `cd ios && pod install && cd ..`
- Clean build: `cd ios && xcodebuild clean && cd ..`

**Android build fails**
- Make sure Android SDK is installed
- Check Java version: `java -version` (should be 11 or 17)

## Development Tips

### Hot Reload

Both backend and frontend support hot reload:
- **Backend**: Flask auto-reloads when you save Python files
- **Frontend**: React Native hot reloads when you save JS/TS files

### Debugging

**Backend:**
```python
# Add print statements
print(f"Received history: {user_history}")

# View logs in terminal running Flask
```

**Frontend:**
```typescript
// Use console.log
console.log('API Response:', response);

// View logs in Metro bundler terminal
// Or use React Native Debugger
```

### Testing API Without Frontend

Use curl or Postman:

```bash
curl -X POST http://localhost:5000/api/workout/recommendation \
  -H "Content-Type: application/json" \
  -d @test_data.json
```

## Next Steps

1. **Add User Authentication**
   - Implement login/signup
   - Store user data in a database

2. **Persist User History**
   - Use AsyncStorage in React Native
   - Or add a database to the backend (PostgreSQL, MongoDB)

3. **Enhanced UI**
   - Add more screens (nutrition, sleep tracking)
   - Implement forms to input daily data
   - Add charts to visualize progress

4. **Improved Recommendations**
   - Fine-tune prompts for better responses
   - Add more context to OpenAI calls
   - Implement caching to reduce API costs

5. **Deploy**
   - Deploy backend to Heroku, Railway, or AWS
   - Configure production API URL
   - Build iOS/Android release versions

## Documentation

- **Backend API**: See `backend/README.md`
- **React Navigation**: See `GymTrainer/NAVIGATION_GUIDE.md`
- **Project Plan**: See `plan.txt`

## Support

If you encounter issues:
1. Check that both backend and frontend are running
2. Verify environment variables are set correctly
3. Check terminal logs for error messages
4. Ensure you have a valid OpenAI API key with credits
