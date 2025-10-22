"""
OpenAI Service
Handles all interactions with OpenAI API for workout recommendations
"""

from openai import OpenAI
import os
from typing import List, Dict


class OpenAIService:
    def __init__(self):
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable is not set")
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4o-mini"  # Using a cost-effective model

    def generate_workout_recommendation(self, user_history: List[Dict]) -> str:
        """
        Generate workout recommendation based on user's history

        Args:
            user_history: List of dictionaries containing workout, nutrition, and sleep data

        Returns:
            String containing the workout recommendation
        """
        prompt = self._build_workout_prompt(user_history)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": """You are a professional personal trainer and fitness coach.
                        Analyze the user's recent workout history, nutrition, and sleep patterns to provide
                        personalized workout recommendations. Consider recovery time, muscle group rotation,
                        energy levels, and overall balance. Be specific and encouraging."""
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=500
            )

            return response.choices[0].message.content

        except Exception as e:
            raise Exception(f"OpenAI API error: {str(e)}")

    def _build_workout_prompt(self, user_history: List[Dict]) -> str:
        """Build the prompt from user history"""
        prompt = "Based on my recent activity:\n\n"

        for i, day in enumerate(user_history):
            day_label = self._get_day_label(i, len(user_history))
            prompt += f"{day_label}:\n"
            prompt += f"  - Workout: {day.get('workout', 'Rest day')}\n"
            prompt += f"  - Nutrition: {day.get('nutrition', 'Not tracked')}\n"
            prompt += f"  - Sleep: {day.get('sleep', 'Not tracked')}\n\n"

        prompt += "What should I work out today? Please provide specific exercises and reasoning."

        return prompt

    def _get_day_label(self, index: int, total: int) -> str:
        """Convert index to day label (e.g., 'Yesterday', '2 days ago')"""
        days_ago = total - index - 1

        if days_ago == 0:
            return "Today"
        elif days_ago == 1:
            return "Yesterday"
        else:
            return f"{days_ago} days ago"

    def generate_nutrition_recommendation(self, user_history: List[Dict]) -> str:
        """
        Generate nutrition recommendation based on user's history
        """
        prompt = self._build_nutrition_prompt(user_history)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": """You are a certified nutritionist and dietitian.
                        Analyze the user's recent meals and workouts to provide personalized
                        nutrition advice. Focus on balanced macros, recovery nutrition, and
                        energy needs based on their training."""
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=400
            )

            return response.choices[0].message.content

        except Exception as e:
            raise Exception(f"OpenAI API error: {str(e)}")

    def _build_nutrition_prompt(self, user_history: List[Dict]) -> str:
        """Build nutrition prompt from user history"""
        prompt = "Based on my recent activity and meals:\n\n"

        for i, day in enumerate(user_history):
            day_label = self._get_day_label(i, len(user_history))
            prompt += f"{day_label}:\n"
            prompt += f"  - Workout: {day.get('workout', 'Rest day')}\n"
            prompt += f"  - Meals: {day.get('nutrition', 'Not tracked')}\n\n"

        prompt += "What should I eat today to support my training and recovery?"

        return prompt
