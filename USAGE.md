# 📋 USAGE GUIDE AND EXAMPLES

## Running the Chatbot

### Basic Command
```bash
python chatbot.py
```

---

## Supported Commands

### 1️⃣ Greetings
```
Input: hello
Bot: Hi there! How can I help you?

Input: hi
Bot: Hello! Nice to meet you!

Input: hey
Bot: Hey! What can I do for you?

Input: good morning
Bot: Good morning! Hope you have a great day!

Input: good evening
Bot: Good evening! How's your day going?
```

### 2️⃣ Personal Questions
```
Input: how are you
Bot: I'm doing great! Thanks for asking!

Input: what is your name
Bot: I'm a Rule-Based AI Chatbot, your helpful assistant!

Input: who created you
Bot: I was created by an AI course project!
```

### 3️⃣ Help and Gratitude
```
Input: help
Bot: I'm here to help! Here are some things you can ask me:
    - Say hello or hi
    - Ask 'how are you'
    - Ask 'what is your name'
    - Ask 'who created you'
    - Type 'history' to see our conversation
    - Type 'exit', 'bye', or 'quit' to end the chat

Input: thanks
Bot: You're welcome! Happy to help!

Input: thank you
Bot: My pleasure! Feel free to ask anything else!
```

### 4️⃣ History
```
Input: history
Bot: Shows all previous messages in the conversation
```

### 5️⃣ Exit
```
Input: exit
Bot: Goodbye! Total messages: [count]

Input: bye
Bot: Goodbye! Total messages: [count]

Input: quit
Bot: Goodbye! Total messages: [count]
```

---

## Sample Conversation #1: Quick Chat
```
==================================================
🤖 RULE-BASED AI CHATBOT
==================================================
Welcome! I'm your AI chatbot assistant.
Type 'help' for available commands.
Type 'exit', 'bye', or 'quit' to end the chat.
==================================================

You: hi
Bot: Hello! Nice to meet you!

You: what is your name
Bot: I'm a Rule-Based AI Chatbot, your helpful assistant!

You: exit
Bot:
==================================================
👋 GOODBYE!
==================================================
Thanks for chatting with me!
Total messages exchanged: 2
See you next time! 🚀
==================================================
```

---

## Sample Conversation #2: Extended Chat with History
```
You: hello
Bot: Hi there! How can I help you?

You: how are you
Bot: I'm doing great! Thanks for asking!

You: who created you
Bot: I was created by an AI course project!

You: history
Bot:
==================================================
📝 CHAT HISTORY
==================================================
1. hello
2. how are you
3. who created you
==================================================

You: thanks
Bot: You're welcome! Happy to help!

You: bye
Bot:
==================================================
👋 GOODBYE!
==================================================
Thanks for chatting with me!
Total messages exchanged: 5
See you next time! 🚀
==================================================
```

---

## Sample Conversation #3: Help and Exploration
```
You: help
Bot: I'm here to help! Here are some things you can ask me:
    - Say hello or hi
    - Ask 'how are you'
    - Ask 'what is your name'
    - Ask 'who created you'
    - Type 'history' to see our conversation
    - Type 'exit', 'bye', or 'quit' to end the chat

You: hello
Bot: Hi there! How can I help you?

You: good morning
Bot: Good morning! Hope you have a great day!

You: quit
Bot:
==================================================
👋 GOODBYE!
==================================================
Thanks for chatting with me!
Total messages exchanged: 4
See you next time! 🚀
==================================================
```

---

## Key Features Demonstrated

### ✅ Input Sanitization
- Automatically converts to lowercase
- Removes extra whitespace
- Case-insensitive matching

### ✅ Dictionary Lookup
- Fast response retrieval
- No long if-elif chains
- Easy to extend

### ✅ Message Tracking
- Counts all messages
- Displays statistics at exit

### ✅ Conversation History
- Stores all user inputs
- Displays via 'history' command
- Formatted output

### ✅ Professional UI
- Welcome banner on startup
- Formatted responses
- Goodbye message with statistics

---

## Common Issues & Solutions

### ❓ Issue: Bot doesn't recognize my message
**Solution:** 
- Use exact phrases from the help menu
- Type in lowercase
- Avoid extra words

**Example:**
- ❌ `hello there` → Not recognized
- ✅ `hello` → Recognized

### ❓ Issue: How do I customize responses?
**Solution:**
1. Open `chatbot.py` with a text editor
2. Find the `RESPONSES` dictionary (around line 20)
3. Edit or add responses:
```python
"hello": "Your custom greeting here!",
"new intent": "Your custom response!",
```

### ❓ Issue: Can I run this on my computer?
**Solution:**
- Requires Python 3.6+ (check: `python --version`)
- No other dependencies needed
- Works on Windows, Mac, Linux

### ❓ Issue: History shows my 'history' command
**Solution:**
- This is normal behavior
- The 'history' command itself is counted
- View the README for details on this design choice

---

## Testing Your Installation

Run the automated tests:
```bash
python test_chatbot.py
```

Expected output:
```
✓ Test 1: clean_input()
  ✅ Input cleaning works correctly

✓ Test 2: get_response() - Exact Matches
  ✅ Response lookup works correctly

✓ Test 3: get_response() - Unknown Input
  ✅ Default response works correctly

[... more tests ...]

🎉 ALL TESTS PASSED!
```

---

## File Structure Recap

```
rule_based_chatbot/
├── chatbot.py           ← Main program (RUN THIS!)
├── test_chatbot.py      ← Run tests (python test_chatbot.py)
├── README.md            ← Full documentation
├── QUICKSTART.md        ← Quick start guide
├── ARCHITECTURE.md      ← Technical details
├── EXAMPLES.py          ← Advanced examples
├── USAGE.md             ← This file
└── requirements.txt     ← Dependencies (none!)
```

---

## Tips for Learning

1. **Run first** - Experience the chatbot
2. **Read code** - Understand the implementation
3. **Modify** - Add new responses
4. **Extend** - Check EXAMPLES.py for advanced patterns
5. **Build** - Create your own chatbot!

---

## Next Steps

After mastering this basic chatbot:

🎯 **Beginner**
- Modify existing responses
- Add new greetings
- Change the welcome message

🎯 **Intermediate**
- Add 20+ new intents
- Implement fuzzy matching (see EXAMPLES.py)
- Add user name personalization

🎯 **Advanced**
- Create JSON-based intent configuration
- Add conversation context tracking
- Implement intent confidence scoring
- Build a class-based architecture

---

## Resources

- Python Docs: https://docs.python.org/3/
- Learn Python: https://www.python.org/about/gettingstarted/
- Chatbot Concepts: https://en.wikipedia.org/wiki/Chatbot

---

**Enjoy your chatbot experience!** 🤖💬

For more information, see:
- `README.md` - Complete project guide
- `ARCHITECTURE.md` - Technical architecture
- `EXAMPLES.py` - Advanced examples
