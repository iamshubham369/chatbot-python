# 🤖 Rule-Based AI Chatbot

A professional, production-ready chatbot implementation using rule-based logic and dictionary-based responses. No machine learning or external libraries required!

## 📋 Project Overview

This chatbot demonstrates core programming concepts including:
- **IPO Model** (Input → Process → Output)
- **Dictionary-based architecture** for efficient response lookup
- **Input sanitization** and text normalization
- **State management** with conversation tracking
- **Clean code principles** with well-organized functions

## ✨ Features

### Core Features
- ✅ Continuous conversation loop with graceful exit
- ✅ User input sanitization using `lower()` and `strip()`
- ✅ Dictionary-based response system (HashMap) instead of long if-elif statements
- ✅ Safe dictionary lookup using `.get()` method
- ✅ Unknown message handling with friendly default response

### Supported Commands

#### Greetings
```
hello, hi, hey, good morning, good evening
```

#### General Conversation
```
how are you
what is your name
who created you
help
thanks, thank you
```

#### Special Commands
```
history    → Shows previous conversation
exit       → End the chat
bye        → End the chat
quit       → End the chat
```

### Advanced Features
- 📊 Message counting with statistics
- 📝 Chat history tracking and display
- 🎨 Professional terminal formatting with banners
- 👋 Goodbye message with total message count

## 🏗️ Architecture

### Project Structure
```
rule_based_chatbot/
│
├── chatbot.py              # Main chatbot implementation
├── README.md               # This file
├── requirements.txt        # Project dependencies (empty - no external libs)
└── ARCHITECTURE.md         # Detailed architecture documentation
```

### Code Organization

#### Section 1: Response Dictionary
- Predefined intents and responses
- O(1) lookup time complexity
- Easy to extend with new responses

#### Section 2: Utility Functions
- `clean_input()` - Input sanitization
- `get_response()` - Process intent matching
- `show_history()` - Display chat history
- `show_welcome_banner()` - Welcome message
- `show_goodbye_message()` - Exit message with stats

#### Section 3: Main Logic
- `main()` - Orchestrates the conversation loop
- Implements the IPO Model
- Handles all user interactions

#### Section 4: Entry Point
- Proper Python script entry point
- `if __name__ == "__main__"` guard clause

## 🚀 Getting Started

### Prerequisites
- Python 3.6 or higher
- No external dependencies required!

### Installation

1. **Clone/Download the project**
   ```bash
   cd rule_based_chatbot
   ```

2. **Run the chatbot**
   ```bash
   python chatbot.py
   ```

### Usage Example

```
==================================================
🤖 RULE-BASED AI CHATBOT
==================================================
Welcome! I'm your AI chatbot assistant.
Type 'help' for available commands.
Type 'exit', 'bye', or 'quit' to end the chat.
==================================================

You: hello
Bot: Hi there! How can I help you?

You: how are you
Bot: I'm doing great! Thanks for asking!

You: what is your name
Bot: I'm a Rule-Based AI Chatbot, your helpful assistant!

You: history
Bot:
==================================================
📝 CHAT HISTORY
==================================================
1. hello
2. how are you
3. what is your name
==================================================

You: exit
Bot:
==================================================
👋 GOODBYE!
==================================================
Thanks for chatting with me!
Total messages exchanged: 4
See you next time! 🚀
==================================================
```

## 💡 Technical Details

### Input Sanitization
```python
def clean_input(user_text):
    return user_text.strip().lower()
```
- `strip()` - Removes leading/trailing whitespace
- `lower()` - Converts to lowercase for case-insensitive matching

### Dictionary-Based Response System
```python
RESPONSES = {
    "hello": "Hi there! How can I help you?",
    "how are you": "I'm doing great! Thanks for asking!",
    # ... more responses
}

response = RESPONSES.get(user_input, "Sorry, I don't understand that.")
```
- Uses dictionary instead of multiple if-elif statements
- `.get()` method for safe retrieval with default value
- O(1) lookup complexity

### Continuous Conversation Loop
```python
while True:
    user_input = input("You: ").strip()
    # Process and respond
    if cleaned_input in ["exit", "bye", "quit"]:
        break
```

### State Management
- `message_count` - Tracks total messages exchanged
- `chat_history` - Stores all user messages
- Enables features like history display and statistics

## 🎯 Educational Value

This project teaches:

1. **Control Flow**
   - While loops for continuous operations
   - Conditionals for command handling

2. **Data Structures**
   - Dictionaries for response mapping
   - Lists for history tracking

3. **Functions**
   - Function definition and parameters
   - Return values and documentation
   - Single Responsibility Principle

4. **String Operations**
   - `lower()` - Case conversion
   - `strip()` - Whitespace removal
   - `get()` - Safe dictionary access

5. **Code Organization**
   - Function decomposition
   - Comments and documentation
   - Professional structure

6. **IPO Model**
   - Input handling
   - Data processing
   - Output generation

## 📈 How to Extend

### Adding New Responses
Edit the `RESPONSES` dictionary:
```python
RESPONSES = {
    # Existing responses...
    "what time is it": "I don't have access to the current time!",
    "tell me a joke": "Why did the Python go to the gym? To work on its bytes!",
}
```

### Adding New Commands
Modify the `main()` function:
```python
if cleaned_input == "your_command":
    # Your custom logic here
    continue
```

### Enhancing Output
Customize the banner functions:
```python
def show_welcome_banner():
    # Your custom welcome message
    pass
```

## 🔧 Technical Stack

- **Language**: Python 3
- **Architecture**: Rule-Based (Non-ML)
- **Data Structure**: Dictionary (HashMap)
- **External Libraries**: None
- **Code Style**: PEP 8 compliant

## 📚 Code Quality

- ✅ Well-commented code
- ✅ Proper function documentation
- ✅ Clear variable names
- ✅ Single Responsibility Principle
- ✅ DRY (Don't Repeat Yourself)
- ✅ Beginner-friendly structure
- ✅ Production-ready implementation

## 🎓 Learning Path

1. **Beginner**: Run the chatbot, explore conversations
2. **Intermediate**: Add new responses to the dictionary
3. **Advanced**: Extend with new commands and features
4. **Expert**: Refactor to use classes and patterns

## 🐛 Troubleshooting

### Chatbot doesn't respond
- Make sure you're using exact phrases from the RESPONSES dictionary
- Try `help` to see available commands
- Check that your input is properly formatted

### History not working
- History only stores user commands, not bot responses
- Use `history` command to view all your messages

### Exiting the chatbot
- Type `exit`, `bye`, or `quit`
- Case-insensitive (e.g., `EXIT` works too)

## 📝 License

This project is created for educational purposes.

## 👤 Author

AI Course Project - 2026

## 🙏 Contributing

Feel free to fork this project and add your own enhancements!

---

**Happy Chatting!** 🤖💬
