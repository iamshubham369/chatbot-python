"""
Rule-Based AI Chatbot Project
==============================
A simple yet professional chatbot implementation using rule-based logic and dictionary-based responses.
No machine learning or external libraries required.

Author: AI Assistant
Date: 2026-06-19
Version: 1.0
"""

# ============================================================================
# SECTION 1: RESPONSE DICTIONARY (Rule-Based Knowledge Base)
# ============================================================================
# This dictionary stores all predefined intents and their corresponding responses
# Using a dictionary for O(1) lookup time instead of multiple if-elif statements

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
    - Say hello or hi
    - Ask 'how are you'
    - Ask 'what is your name'
    - Ask 'who created you'
    - Type 'history' to see our conversation
    - Type 'exit', 'bye', or 'quit' to end the chat""",
    
    # Gratitude
    "thanks": "You're welcome! Happy to help!",
    "thank you": "My pleasure! Feel free to ask anything else!",
}

# ============================================================================
# SECTION 2: UTILITY FUNCTIONS
# ============================================================================

def clean_input(user_text):
    """
    INPUT: Accept and clean user text
    - Remove leading/trailing whitespace using strip()
    - Convert to lowercase for case-insensitive matching
    
    Args:
        user_text (str): Raw user input
        
    Returns:
        str: Cleaned and normalized text
    """
    return user_text.strip().lower()


def get_response(user_input):
    """
    PROCESS: Match user input with predefined intents
    Uses dictionary .get() method for safe retrieval
    
    Args:
        user_input (str): Cleaned user input
        
    Returns:
        str: Chatbot response based on input matching
    """
    # Direct lookup in the responses dictionary
    response = RESPONSES.get(user_input, None)
    
    # If exact match found, return it
    if response:
        return response
    
    # If no exact match, return default message
    return "Sorry, I don't understand that."


def show_history(chat_history):
    """
    OUTPUT: Display chat history
    Shows all previous user messages in the conversation
    
    Args:
        chat_history (list): List of user messages
        
    Returns:
        None
    """
    if not chat_history:
        print("\n📝 Chat History: Empty")
        return
    
    print("\n" + "=" * 50)
    print("📝 CHAT HISTORY")
    print("=" * 50)
    
    for index, message in enumerate(chat_history, 1):
        print(f"{index}. {message}")
    
    print("=" * 50 + "\n")


def show_welcome_banner():
    """
    Display welcome banner with instructions
    Creates a professional and user-friendly greeting
    
    Returns:
        None
    """
    print("\n" + "=" * 50)
    print("🤖 RULE-BASED AI CHATBOT")
    print("=" * 50)
    print("Welcome! I'm your AI chatbot assistant.")
    print("Type 'help' for available commands.")
    print("Type 'exit', 'bye', or 'quit' to end the chat.")
    print("=" * 50 + "\n")


def show_goodbye_message(total_messages):
    """
    Display goodbye message with statistics
    Shows the total number of messages exchanged
    
    Args:
        total_messages (int): Total count of user messages
        
    Returns:
        None
    """
    print("\n" + "=" * 50)
    print("👋 GOODBYE!")
    print("=" * 50)
    print(f"Thanks for chatting with me!")
    print(f"Total messages exchanged: {total_messages}")
    print("See you next time! 🚀")
    print("=" * 50 + "\n")


# ============================================================================
# SECTION 3: MAIN CHATBOT LOGIC (IPO MODEL)
# ============================================================================
# INPUT → PROCESS → OUTPUT

def main():
    """
    Main function: Orchestrates the chatbot conversation loop
    
    Architecture:
    1. INPUT: Accept user text and clean it
    2. PROCESS: Match with intent dictionary
    3. OUTPUT: Display chatbot response
    4. REPEAT: Until exit command
    """
    
    # Initialize variables for conversation tracking
    message_count = 0
    chat_history = []
    
    # Display welcome banner
    show_welcome_banner()
    
    # ========== CONTINUOUS CONVERSATION LOOP ==========
    while True:
        # INPUT PHASE: Get user input
        user_input = input("You: ").strip()
        
        # Skip empty inputs
        if not user_input:
            continue
        
        # Clean the input (normalize for matching)
        cleaned_input = clean_input(user_input)
        
        # Increment message counter
        message_count += 1
        
        # Add to chat history
        chat_history.append(cleaned_input)
        
        # Check for exit commands
        if cleaned_input in ["exit", "bye", "quit"]:
            show_goodbye_message(message_count)
            break
        
        # Check for history command
        if cleaned_input == "history":
            show_history(chat_history[:-1])  # Exclude the 'history' command itself
            continue
        
        # PROCESS & OUTPUT PHASE: Get and display response
        response = get_response(cleaned_input)
        print(f"Bot: {response}\n")
    
    # ========== END OF CONVERSATION ==========


# ============================================================================
# SECTION 4: PROGRAM ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    """
    Entry point for the chatbot application
    This ensures main() only runs when script is executed directly
    """
    main()
