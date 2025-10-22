"""
Gym Trainer API
Flask backend for workout and nutrition recommendations using OpenAI
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os

from api.openai_service import OpenAIService

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for React Native

# Initialize OpenAI service
openai_service = OpenAIService()


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Gym Trainer API is running'
    }), 200


@app.route('/api/workout/recommendation', methods=['POST'])
def get_workout_recommendation():
    """
    Get workout recommendation based on user history

    Request body:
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
            }
        ]
    }
    """
    try:
        data = request.get_json()

        if not data or 'history' not in data:
            return jsonify({
                'error': 'Missing required field: history'
            }), 400

        user_history = data['history']

        if not isinstance(user_history, list) or len(user_history) == 0:
            return jsonify({
                'error': 'History must be a non-empty array'
            }), 400

        # Generate recommendation using OpenAI
        recommendation = openai_service.generate_workout_recommendation(user_history)

        return jsonify({
            'recommendation': recommendation,
            'status': 'success'
        }), 200

    except Exception as e:
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500


@app.route('/api/nutrition/recommendation', methods=['POST'])
def get_nutrition_recommendation():
    """
    Get nutrition recommendation based on user history

    Request body: Same as workout endpoint
    """
    try:
        data = request.get_json()

        if not data or 'history' not in data:
            return jsonify({
                'error': 'Missing required field: history'
            }), 400

        user_history = data['history']

        if not isinstance(user_history, list) or len(user_history) == 0:
            return jsonify({
                'error': 'History must be a non-empty array'
            }), 400

        # Generate recommendation using OpenAI
        recommendation = openai_service.generate_nutrition_recommendation(user_history)

        return jsonify({
            'recommendation': recommendation,
            'status': 'success'
        }), 200

    except Exception as e:
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500


@app.route('/api/questions/generate', methods=['POST'])
def generate_questions():
    """
    Generate suggested questions based on user history
    """
    try:
        data = request.get_json()
        user_history = data.get('history', [])

        # For now, return static questions
        # Later, this can be AI-generated
        questions = [
            "What should I work out today?",
            "What should I eat for recovery?",
            "Am I overtraining?",
            "How can I improve my sleep for better gains?"
        ]

        return jsonify({
            'questions': questions,
            'status': 'success'
        }), 200

    except Exception as e:
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV') == 'development'

    print(f"Starting Gym Trainer API on port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)
