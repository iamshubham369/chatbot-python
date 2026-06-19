"""
Rule-Based AI Chatbot - Web Application Backend
===============================================
Flask-based web server for the Rule-Based AI Chatbot

Author: AI Assistant
Date: 2026-06-19
Version: 2.0 (Web)
"""

from flask import Flask, render_template, request, jsonify
from datetime import datetime
import json

# ============================================================================
# SECTION 1: RESPONSE DICTIONARY (Rule-Based Knowledge Base)
# ============================================================================

RESPONSES = {
    # Greetings
    "hello": "Hi there! How can I help you?",
    "hi": "Hello! Nice to meet you!",
    "hey": "Hey! What can I do for you?",
    "good morning": "Good morning! Hope you have a great day!",
    "good evening": "Good evening! How's your day going?",
    
    # Personal Questions
    "how are you": "I'm doing great! Thanks for asking!",
    "what is your name": "I'm a Rule-Based AI Chatbot, your helpful assistant!",
    "who created you": "I was created by an AI course project!",
    
    # General Help
    "help": """I'm here to help! Here are some things you can ask me:
• Say hello or hi
• Ask 'how are you'
• Ask 'what is your name'
• Ask 'who created you'
• Type 'history' to see our conversation
• Type 'clear' to clear the chat""",
    
    # Gratitude
    "thanks": "You're welcome! Happy to help!",
    "thank you": "My pleasure! Feel free to ask anything else!",
}

# ============================================================================
# SECTION 2: CHATBOT ENGINE
# ============================================================================

class ChatbotEngine:
    """
    Rule-based chatbot engine that manages conversation state
    """
    
    def __init__(self):
        self.conversation_history = []
        self.message_count = 0
    
    def clean_input(self, user_text):
        """Clean and normalize user input"""
        return user_text.strip().lower()
    
    def get_response(self, user_input):
        """Get response from knowledge base"""
        response = RESPONSES.get(user_input, None)
        
        if response:
            return response
        
        return "Sorry, I don't understand that. Try typing 'help' for available commands!"
    
    def process_message(self, user_message):
        """
        Process a user message and return bot response
        
        Args:
            user_message (str): Raw user input
            
        Returns:
            dict: Contains bot response and metadata
        """
        # Clean input
        cleaned_input = self.clean_input(user_message)
        
        # Increment counter
        self.message_count += 1
        
        # Add to history
        self.conversation_history.append({
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "user": user_message,
            "cleaned": cleaned_input
        })
        
        # Get response
        bot_response = self.get_response(cleaned_input)
        
        return {
            "status": "success",
            "user_message": user_message,
            "bot_response": bot_response,
            "message_count": self.message_count,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }
    
    def get_history(self):
        """Get conversation history"""
        history = []
        for i, item in enumerate(self.conversation_history, 1):
            history.append({
                "number": i,
                "message": item["user"],
                "timestamp": item["timestamp"]
            })
        return history
    
    def clear_history(self):
        """Clear conversation history and reset counter"""
        self.conversation_history = []
        self.message_count = 0
        return {"status": "cleared", "message": "Chat history cleared!"}
    
    def get_stats(self):
        """Get conversation statistics"""
        return {
            "total_messages": self.message_count,
            "unique_messages": len(set(item["cleaned"] for item in self.conversation_history)),
            "conversation_started": self.conversation_history[0]["timestamp"] if self.conversation_history else "N/A"
        }


# ============================================================================
# SECTION 3: FLASK APPLICATION SETUP
# ============================================================================

app = Flask(__name__, template_folder='templates', static_folder='static')
chatbot = ChatbotEngine()

# ============================================================================
# SECTION 4: ROUTES
# ============================================================================

@app.route('/')
def home():
    """Serve the main chatbot interface"""
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    """
    API endpoint for chatting
    Expects JSON: {"message": "user message"}
    Returns JSON: {response data}
    """
    try:
        data = request.get_json()
        
        if not data or 'message' not in data:
            return jsonify({"status": "error", "message": "No message provided"}), 400
        
        user_message = data['message'].strip()
        
        if not user_message:
            return jsonify({"status": "error", "message": "Empty message"}), 400
        
        # Process message through chatbot
        response = chatbot.process_message(user_message)
        
        return jsonify(response), 200
    
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route('/api/history', methods=['GET'])
def get_history():
    """
    API endpoint to get chat history
    Returns JSON: {history: [...]}
    """
    try:
        history = chatbot.get_history()
        return jsonify({
            "status": "success",
            "history": history,
            "total": len(history)
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route('/api/clear', methods=['POST'])
def clear_chat():
    """
    API endpoint to clear chat history
    Returns JSON: {status message}
    """
    try:
        result = chatbot.clear_history()
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """
    API endpoint to get conversation statistics
    Returns JSON: {stats data}
    """
    try:
        stats = chatbot.get_stats()
        return jsonify({
            "status": "success",
            "stats": stats
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route('/api/intents', methods=['GET'])
def get_intents():
    """
    API endpoint to get available intents
    Returns JSON: {intents: [...]}
    """
    try:
        intents = list(RESPONSES.keys())
        return jsonify({
            "status": "success",
            "intents": intents,
            "total": len(intents)
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# ============================================================================
# SECTION 5: ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"status": "error", "message": "Endpoint not found"}), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({"status": "error", "message": "Internal server error"}), 500


# ============================================================================
# SECTION 6: APPLICATION ENTRY POINT
# ============================================================================

if __name__ == '__main__':
    """
    Run the Flask web application
    
    Development mode: app.run(debug=True)
    Production mode: Use gunicorn or similar
    """
    print("=" * 60)
    print("🤖 Rule-Based AI Chatbot - Web Application")
    print("=" * 60)
    print("Server starting on: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 60 + "\n")
    
    # Run Flask app in debug mode (development)
    app.run(debug=True, host='localhost', port=5000)
