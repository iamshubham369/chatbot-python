"""
Advanced Chatbot Extension Examples
===================================
This file demonstrates various ways to extend the basic chatbot.py
Copy and adapt these examples to add new features.

Note: These are examples only. To use them, integrate them into chatbot.py
"""

# ============================================================================
# EXAMPLE 1: Adding More Responses
# ============================================================================

EXTENDED_RESPONSES = {
    # Original responses...
    "hello": "Hi there! How can I help you?",
    
    # Additional conversation topics
    "what is python": "Python is a versatile programming language known for simplicity and readability!",
    "what is ai": "AI (Artificial Intelligence) refers to computer systems designed to perform tasks that typically require human intelligence.",
    "what is coding": "Coding is the process of writing instructions for computers using programming languages.",
    "tell me a joke": "Why did the Python go to the gym? To work on its bytes! 💪",
    "what is machine learning": "Machine Learning is a branch of AI where systems learn from data without being explicitly programmed.",
    
    # More casual responses
    "you are awesome": "Thanks! I appreciate that! 😊",
    "you are great": "Thanks for the compliment!",
    "i love coding": "That's awesome! Keep up the great coding! 💻",
    "i love python": "Python is amazing! You have great taste! 🐍",
}


# ============================================================================
# EXAMPLE 2: Multi-Word Intent Matching
# ============================================================================

def fuzzy_match(user_input, response_dict, threshold=0.8):
    """
    Advanced: Fuzzy matching to handle typos and variations
    This is more forgiving than exact matching
    
    Requires: from difflib import SequenceMatcher
    
    Args:
        user_input (str): Cleaned user input
        response_dict (dict): Response dictionary
        threshold (float): Matching threshold (0-1)
        
    Returns:
        str: Best matched response or default
    """
    from difflib import SequenceMatcher
    
    best_match = None
    best_ratio = 0
    
    for intent in response_dict.keys():
        ratio = SequenceMatcher(None, user_input, intent).ratio()
        if ratio > best_ratio:
            best_ratio = ratio
            best_match = intent
    
    if best_ratio >= threshold:
        return response_dict[best_match]
    return "Sorry, I don't understand that."


# ============================================================================
# EXAMPLE 3: Intent Categories with Functions
# ============================================================================

class ChatbotIntents:
    """
    Object-oriented approach to managing intents and responses
    More scalable for larger chatbots
    """
    
    def __init__(self):
        self.intents = {
            "greetings": self.handle_greetings,
            "questions": self.handle_questions,
            "help": self.handle_help,
            "jokes": self.handle_jokes,
        }
    
    def handle_greetings(self, user_input):
        """Handle greeting intents"""
        greetings = {
            "hello": "Hi there!",
            "hi": "Hello!",
            "hey": "Hey! What's up?",
        }
        return greetings.get(user_input, "Unknown greeting")
    
    def handle_questions(self, user_input):
        """Handle question intents"""
        questions = {
            "how are you": "I'm doing great!",
            "what is your name": "I'm a chatbot!",
        }
        return questions.get(user_input, "Unknown question")
    
    def handle_help(self, user_input):
        """Handle help intents"""
        return "Type 'help' to see available commands!"
    
    def handle_jokes(self, user_input):
        """Handle joke intents"""
        jokes = {
            "tell me a joke": "Why did Python go to school? To improve its class! 📚",
        }
        return jokes.get(user_input, "Want a joke?")


# ============================================================================
# EXAMPLE 4: Conversation Context Tracking
# ============================================================================

class ConversationContext:
    """
    Track conversation state and context
    Enables more advanced features
    """
    
    def __init__(self):
        self.user_name = None
        self.topic = None
        self.message_count = 0
        self.last_intent = None
        self.conversation_history = []
    
    def update_context(self, user_input, response):
        """Update conversation context"""
        self.conversation_history.append({
            "input": user_input,
            "response": response,
            "timestamp": self.get_timestamp()
        })
        self.message_count += 1
    
    def get_timestamp(self):
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def set_user_name(self, name):
        """Store user name for personalization"""
        self.user_name = name
    
    def get_personalized_response(self, response):
        """Add personalization to response"""
        if self.user_name:
            return f"{self.user_name}, {response.lower()}"
        return response


# ============================================================================
# EXAMPLE 5: User Name Detection and Personalization
# ============================================================================

def personalized_main():
    """
    Enhanced main function with user name capture
    Demonstrates personalization technique
    """
    print("🤖 Personalized Chatbot")
    print("=" * 50)
    
    user_name = input("What's your name? ").strip().title()
    print(f"Nice to meet you, {user_name}! How can I help?\n")
    
    while True:
        user_input = input(f"{user_name}: ").strip().lower()
        
        if user_input in ["exit", "quit", "bye"]:
            print(f"Bot: Goodbye, {user_name}! 👋")
            break
        
        # Example personalized response
        if user_input == "hello":
            print(f"Bot: Hello, {user_name}! Great to see you again! 😊\n")
        else:
            print(f"Bot: I appreciate that, {user_name}!\n")


# ============================================================================
# EXAMPLE 6: Conversation Statistics
# ============================================================================

def print_detailed_statistics(chat_history, message_count):
    """
    Generate detailed conversation statistics
    """
    print("\n" + "=" * 60)
    print("📊 DETAILED CONVERSATION STATISTICS")
    print("=" * 60)
    print(f"Total Messages:           {message_count}")
    print(f"Unique Messages:          {len(set(chat_history))}")
    print(f"Most Used Command:        {get_most_common(chat_history) if chat_history else 'N/A'}")
    print(f"Average Message Length:   {get_avg_length(chat_history):.1f} chars")
    print(f"Conversation Duration:    ~{message_count} exchanges")
    print("=" * 60 + "\n")


def get_most_common(items):
    """Get most common item in list"""
    if not items:
        return None
    return max(set(items), key=items.count)


def get_avg_length(items):
    """Calculate average length of items"""
    if not items:
        return 0
    return sum(len(item) for item in items) / len(items)


# ============================================================================
# EXAMPLE 7: JSON-Based Intent Configuration
# ============================================================================

import json

def load_intents_from_json(filepath):
    """
    Load intents from external JSON file
    Enables easy configuration without code changes
    
    Example JSON file:
    {
        "greetings": {
            "hello": "Hi there!",
            "hi": "Hello!"
        },
        "questions": {
            "how are you": "I'm great!",
            "what is your name": "I'm a chatbot!"
        }
    }
    """
    try:
        with open(filepath, 'r') as file:
            intents = json.load(file)
        
        # Flatten nested structure
        flat_intents = {}
        for category, responses in intents.items():
            flat_intents.update(responses)
        
        return flat_intents
    except FileNotFoundError:
        print(f"Error: Could not find {filepath}")
        return {}


# ============================================================================
# EXAMPLE 8: Logging and Debugging
# ============================================================================

def log_conversation(message, level="INFO"):
    """
    Simple logging function for debugging
    
    Usage:
        log_conversation("User said hello", "DEBUG")
        log_conversation("Error occurred", "ERROR")
    """
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {level}: {message}")


def enable_debug_mode():
    """
    Enable debug mode for chatbot
    Shows additional information during execution
    """
    DEBUG = True
    if DEBUG:
        log_conversation("Debug mode enabled", "DEBUG")
        log_conversation("Starting chatbot initialization", "DEBUG")


# ============================================================================
# EXAMPLE 9: Response Confidence Scoring
# ============================================================================

def get_response_with_confidence(user_input, response_dict):
    """
    Return response with confidence score
    Indicates how well the input matched an intent
    """
    if user_input in response_dict:
        return response_dict[user_input], 1.0  # Perfect match
    
    # Partial matching
    matches = [intent for intent in response_dict.keys() 
               if user_input in intent or intent in user_input]
    
    if matches:
        return response_dict[matches[0]], 0.5  # Partial match
    
    return "Sorry, I don't understand that.", 0.0  # No match


# ============================================================================
# EXAMPLE 10: Integration Example - Enhanced Chatbot Class
# ============================================================================

class EnhancedChatbot:
    """
    Production-ready chatbot class
    Demonstrates OOP principles and advanced features
    """
    
    def __init__(self, name="AI Chatbot"):
        self.name = name
        self.responses = EXTENDED_RESPONSES
        self.chat_history = []
        self.message_count = 0
        self.context = ConversationContext()
    
    def clean_input(self, user_text):
        """Clean and normalize user input"""
        return user_text.strip().lower()
    
    def get_response(self, user_input):
        """Get response with confidence tracking"""
        return self.responses.get(user_input, "Sorry, I don't understand that.")
    
    def process_message(self, user_input):
        """Process user message"""
        cleaned = self.clean_input(user_input)
        response = self.get_response(cleaned)
        
        self.message_count += 1
        self.chat_history.append(cleaned)
        self.context.update_context(cleaned, response)
        
        return response
    
    def start(self):
        """Start the chatbot"""
        print(f"\n🤖 {self.name}")
        print("=" * 50)
        print("Type 'exit' to quit\n")
        
        while True:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            cleaned = self.clean_input(user_input)
            
            if cleaned in ["exit", "quit", "bye"]:
                print(f"Bot: Goodbye! Total messages: {self.message_count}")
                break
            
            response = self.process_message(user_input)
            print(f"Bot: {response}\n")


# ============================================================================
# USAGE EXAMPLES
# ============================================================================

if __name__ == "__main__":
    """
    Uncomment any example below to test it:
    """
    
    # Example 1: Simple personalized chat
    # personalized_main()
    
    # Example 2: Enhanced chatbot class
    # chatbot = EnhancedChatbot("Advanced Chatbot")
    # chatbot.start()
    
    # Example 3: Load intents from JSON
    # intents = load_intents_from_json("intents.json")
    # print(intents)
    
    # Example 4: Test fuzzy matching
    # result = fuzzy_match("helo", EXTENDED_RESPONSES)
    # print(result)
    
    print("Advanced Chatbot Examples")
    print("See code comments for usage instructions")
