"""
Supabase Client
Handles all interactions with Supabase database
"""

from supabase import create_client, Client
from typing import List, Dict, Optional
import os
from datetime import datetime


class SupabaseClient:
    def __init__(self):
        supabase_url = os.getenv('SUPABASE_URL')
        supabase_key = os.getenv('SUPABASE_KEY')

        if not supabase_url or not supabase_key:
            raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set in environment variables")

        self.client: Client = create_client(supabase_url, supabase_key)

    async def save_user_history(self, user_id: str, history: List[Dict]) -> Dict:
        """
        Save or update user's workout history in Supabase

        Args:
            user_id: User identifier
            history: List of workout history days

        Returns:
            Supabase response
        """
        data = {
            "user_id": user_id,
            "history": history,
            "updated_at": datetime.utcnow().isoformat()
        }

        # Upsert (insert or update if exists)
        response = self.client.table('user_history').upsert(
            data,
            on_conflict='user_id'
        ).execute()

        return response.data

    async def get_user_history(self, user_id: str) -> Optional[List[Dict]]:
        """
        Get user's workout history from Supabase

        Args:
            user_id: User identifier

        Returns:
            User's workout history or None if not found
        """
        response = self.client.table('user_history').select('history').eq(
            'user_id', user_id
        ).execute()

        if response.data and len(response.data) > 0:
            return response.data[0]['history']

        return None

    async def save_recommendation(
        self,
        user_id: str,
        recommendation_type: str,
        recommendation: str,
        history: List[Dict]
    ) -> Dict:
        """
        Save a recommendation to Supabase

        Args:
            user_id: User identifier
            recommendation_type: Type of recommendation (workout, nutrition)
            recommendation: The AI-generated recommendation text
            history: The history data used to generate the recommendation

        Returns:
            Supabase response
        """
        data = {
            "user_id": user_id,
            "recommendation_type": recommendation_type,
            "recommendation": recommendation,
            "history_snapshot": history,
            "created_at": datetime.utcnow().isoformat()
        }

        response = self.client.table('recommendations').insert(data).execute()

        return response.data

    async def get_user_recommendations(
        self,
        user_id: str,
        limit: int = 10
    ) -> List[Dict]:
        """
        Get user's past recommendations from Supabase

        Args:
            user_id: User identifier
            limit: Number of recommendations to retrieve

        Returns:
            List of past recommendations
        """
        response = self.client.table('recommendations').select(
            '*'
        ).eq(
            'user_id', user_id
        ).order(
            'created_at', desc=True
        ).limit(limit).execute()

        return response.data if response.data else []

    async def create_user_profile(self, user_id: str, email: str, name: str = None) -> Dict:
        """
        Create a user profile in Supabase

        Args:
            user_id: User identifier
            email: User email
            name: User name (optional)

        Returns:
            Created profile data
        """
        data = {
            "user_id": user_id,
            "email": email,
            "name": name,
            "created_at": datetime.utcnow().isoformat()
        }

        response = self.client.table('users').insert(data).execute()

        return response.data

    async def get_user_profile(self, user_id: str) -> Optional[Dict]:
        """
        Get user profile from Supabase

        Args:
            user_id: User identifier

        Returns:
            User profile or None if not found
        """
        response = self.client.table('users').select('*').eq(
            'user_id', user_id
        ).execute()

        if response.data and len(response.data) > 0:
            return response.data[0]

        return None
