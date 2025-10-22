"""
Gym Trainer API - FastAPI Backend
FastAPI backend for workout and nutrition recommendations using OpenAI + Supabase
"""

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import List, Optional, Dict
import os

from api.openai_service import OpenAIService
from api.supabase_client import SupabaseClient
from api.auth_service import AuthService

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Gym Trainer API",
    description="AI-powered workout and nutrition recommendations",
    version="1.0.0"
)

# Configure CORS for React Native
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your React Native app's origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
openai_service = OpenAIService()
supabase_client = SupabaseClient()
auth_service = AuthService()


# Pydantic models for request/response validation
class UserHistoryDay(BaseModel):
    workout: str
    nutrition: str
    sleep: str


class WorkoutRecommendationRequest(BaseModel):
    history: List[UserHistoryDay]
    user_id: Optional[str] = None


class RecommendationResponse(BaseModel):
    recommendation: str
    status: str = "success"


class ErrorResponse(BaseModel):
    error: str
    status: str = "error"


class HealthResponse(BaseModel):
    status: str
    message: str


class SignUpRequest(BaseModel):
    email: str
    password: str
    name: Optional[str] = None


class SignInRequest(BaseModel):
    email: str
    password: str


class AuthResponse(BaseModel):
    user: Dict
    session: Dict
    status: str = "success"


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        message="Gym Trainer API is running"
    )


@app.post("/api/auth/signup", response_model=AuthResponse)
async def sign_up(request: SignUpRequest):
    """
    Sign up a new user

    Args:
        request: Email, password, and optional name

    Returns:
        User data and session tokens
    """
    try:
        result = auth_service.sign_up(
            email=request.email,
            password=request.password,
            name=request.name
        )

        return AuthResponse(**result)

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@app.post("/api/auth/signin", response_model=AuthResponse)
async def sign_in(request: SignInRequest):
    """
    Sign in an existing user

    Args:
        request: Email and password

    Returns:
        User data and session tokens
    """
    try:
        result = auth_service.sign_in(
            email=request.email,
            password=request.password
        )

        return AuthResponse(**result)

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )


@app.post("/api/auth/signout")
async def sign_out():
    """Sign out the current user"""
    try:
        result = auth_service.sign_out("")
        return result

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@app.post("/api/workout/recommendation", response_model=RecommendationResponse)
async def get_workout_recommendation(request: WorkoutRecommendationRequest):
    """
    Get workout recommendation based on user history

    Args:
        request: Contains user history and optional user_id

    Returns:
        AI-generated workout recommendation
    """
    try:
        # Convert Pydantic models to dicts for OpenAI service
        user_history = [day.model_dump() for day in request.history]

        # Generate recommendation using OpenAI
        recommendation = openai_service.generate_workout_recommendation(user_history)

        # If user_id provided, save recommendation to Supabase
        if request.user_id:
            await supabase_client.save_recommendation(
                user_id=request.user_id,
                recommendation_type="workout",
                recommendation=recommendation,
                history=user_history
            )

        return RecommendationResponse(
            recommendation=recommendation,
            status="success"
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@app.post("/api/nutrition/recommendation", response_model=RecommendationResponse)
async def get_nutrition_recommendation(request: WorkoutRecommendationRequest):
    """
    Get nutrition recommendation based on user history

    Args:
        request: Contains user history and optional user_id

    Returns:
        AI-generated nutrition recommendation
    """
    try:
        # Convert Pydantic models to dicts for OpenAI service
        user_history = [day.model_dump() for day in request.history]

        # Generate recommendation using OpenAI
        recommendation = openai_service.generate_nutrition_recommendation(user_history)

        # If user_id provided, save recommendation to Supabase
        if request.user_id:
            await supabase_client.save_recommendation(
                user_id=request.user_id,
                recommendation_type="nutrition",
                recommendation=recommendation,
                history=user_history
            )

        return RecommendationResponse(
            recommendation=recommendation,
            status="success"
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@app.post("/api/history/save")
async def save_user_history(
    user_id: str,
    history: List[UserHistoryDay]
):
    """
    Save user workout history to Supabase

    Args:
        user_id: User identifier
        history: List of workout history days

    Returns:
        Success message
    """
    try:
        history_data = [day.model_dump() for day in history]
        result = await supabase_client.save_user_history(user_id, history_data)

        return {
            "message": "History saved successfully",
            "status": "success",
            "data": result
        }

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@app.get("/api/history/{user_id}")
async def get_user_history(user_id: str):
    """
    Get user workout history from Supabase

    Args:
        user_id: User identifier

    Returns:
        User's workout history
    """
    try:
        history = await supabase_client.get_user_history(user_id)

        return {
            "history": history,
            "status": "success"
        }

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@app.get("/api/recommendations/{user_id}")
async def get_user_recommendations(user_id: str, limit: int = 10):
    """
    Get user's past recommendations from Supabase

    Args:
        user_id: User identifier
        limit: Number of recommendations to retrieve

    Returns:
        User's past recommendations
    """
    try:
        recommendations = await supabase_client.get_user_recommendations(user_id, limit)

        return {
            "recommendations": recommendations,
            "status": "success"
        }

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", 5001))

    print(f"Starting Gym Trainer API on port {port}")
    print(f"API Documentation: http://localhost:{port}/docs")

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=True  # Auto-reload on code changes
    )
