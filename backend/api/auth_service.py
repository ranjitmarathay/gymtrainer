"""
Authentication Service
Handles user authentication with Supabase
"""

from supabase import create_client, Client
import os
from typing import Dict, Optional


class AuthService:
    def __init__(self):
        supabase_url = os.getenv('SUPABASE_URL')
        supabase_key = os.getenv('SUPABASE_KEY')

        if not supabase_url or not supabase_key:
            raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set")

        self.client: Client = create_client(supabase_url, supabase_key)

    def sign_up(self, email: str, password: str, name: str = None) -> Dict:
        """
        Sign up a new user

        Args:
            email: User email
            password: User password
            name: User display name (optional)

        Returns:
            User data and session
        """
        try:
            # Create auth user
            response = self.client.auth.sign_up({
                "email": email,
                "password": password,
                "options": {
                    "data": {
                        "name": name
                    }
                }
            })

            if response.user:
                # Create user profile in database
                self.client.table('users').insert({
                    "user_id": response.user.id,
                    "email": email,
                    "name": name
                }).execute()

            return {
                "user": {
                    "id": response.user.id,
                    "email": response.user.email,
                    "name": name
                },
                "session": {
                    "access_token": response.session.access_token if response.session else None,
                    "refresh_token": response.session.refresh_token if response.session else None
                }
            }

        except Exception as e:
            raise Exception(f"Sign up failed: {str(e)}")

    def sign_in(self, email: str, password: str) -> Dict:
        """
        Sign in an existing user

        Args:
            email: User email
            password: User password

        Returns:
            User data and session
        """
        try:
            response = self.client.auth.sign_in_with_password({
                "email": email,
                "password": password
            })

            # Get user profile from database
            profile = self.client.table('users').select('*').eq(
                'user_id', response.user.id
            ).execute()

            user_data = profile.data[0] if profile.data else {}

            return {
                "user": {
                    "id": response.user.id,
                    "email": response.user.email,
                    "name": user_data.get('name')
                },
                "session": {
                    "access_token": response.session.access_token,
                    "refresh_token": response.session.refresh_token
                }
            }

        except Exception as e:
            raise Exception(f"Sign in failed: {str(e)}")

    def sign_out(self, access_token: str) -> Dict:
        """
        Sign out a user

        Args:
            access_token: User's access token

        Returns:
            Success message
        """
        try:
            self.client.auth.sign_out()
            return {"message": "Signed out successfully"}

        except Exception as e:
            raise Exception(f"Sign out failed: {str(e)}")

    def verify_token(self, access_token: str) -> Optional[Dict]:
        """
        Verify a JWT token and return user data

        Args:
            access_token: JWT access token

        Returns:
            User data if token is valid, None otherwise
        """
        try:
            response = self.client.auth.get_user(access_token)

            if response.user:
                return {
                    "id": response.user.id,
                    "email": response.user.email
                }

            return None

        except Exception as e:
            return None

    def refresh_session(self, refresh_token: str) -> Dict:
        """
        Refresh an expired session

        Args:
            refresh_token: Refresh token

        Returns:
            New session tokens
        """
        try:
            response = self.client.auth.refresh_session(refresh_token)

            return {
                "session": {
                    "access_token": response.session.access_token,
                    "refresh_token": response.session.refresh_token
                }
            }

        except Exception as e:
            raise Exception(f"Token refresh failed: {str(e)}")
