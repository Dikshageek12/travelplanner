# Setup Instructions for AI Trip Planner

## Getting Your Gemini API Key

1. Visit Google AI Studio: https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated API key
5. Open the `.env` file in your project root
6. Replace `your_gemini_api_key_here` with your actual API key

Example:
```
GEMINI_API_KEY=AIzaSyBxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

## Testing the AI Feature

1. Make sure your Django server is running
2. Go to your dashboard at http://127.0.0.1:8000/accounts/dashboard/
3. Click the "Ask AI to Plan My Trip" button
4. Fill out the form with your travel preferences
5. Click "Generate My AI Trip Plan"
6. The AI will create a personalized itinerary for you!

## Features Included

- ✅ Comprehensive trip planning form
- ✅ AI-powered itinerary generation using Google Gemini
- ✅ Personalized recommendations based on:
  - Budget range
  - Travel duration
  - Transportation preferences
  - Accommodation type
  - Personal interests
  - Special requirements
- ✅ Beautiful, responsive UI
- ✅ Loading states and error handling
- ✅ Formatted output with proper styling

## Note

The AI feature requires an active internet connection and a valid Gemini API key. The API has usage limits, so for production use, consider implementing rate limiting and user quotas.
