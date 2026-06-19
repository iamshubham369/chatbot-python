# 🌐 Web App Quick Start

Get the web version running in 2 minutes!

---

## Step 1: Install Flask
```bash
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed Flask-2.3.3 Werkzeug-2.3.7
```

---

## Step 2: Start the Server
```bash
python web_app.py
```

**Expected output:**
```
============================================================
🤖 Rule-Based AI Chatbot - Web Application
============================================================
Server starting on: http://localhost:5000
Press Ctrl+C to stop the server
============================================================

 * Serving Flask app 'web_app'
 * Debug mode: on
 * Running on http://localhost:5000
```

---

## Step 3: Open in Browser

### Option 1: Click the Link
In terminal, hold Ctrl and click: `http://localhost:5000`

### Option 2: Copy & Paste
1. Copy: `http://localhost:5000`
2. Paste in browser address bar
3. Press Enter

### Option 3: Manual Entry
1. Open any web browser
2. Go to address bar
3. Type: `localhost:5000`
4. Press Enter

---

## That's It! 🎉

You should see:
- ✅ Beautiful purple gradient interface
- ✅ Chat panel on the left
- ✅ Statistics and history on the right
- ✅ Ready to chat!

---

## Try These First Messages

1. **hello** - Simple greeting
2. **how are you** - Personal question
3. **help** - See all commands
4. **thanks** - Show gratitude

---

## Stop the Server

Press: `Ctrl + C` in the terminal

---

## Troubleshooting

### "Port 5000 already in use"
```bash
# Use different port
python web_app.py --port 5001
```

### "ModuleNotFoundError: No module named 'flask'"
```bash
# Reinstall Flask
pip install flask==2.3.3
```

### "Browser shows 'Connection refused'"
1. Check terminal - is server running?
2. Wait 5 seconds after starting
3. Try: `http://localhost:5000` (not just localhost)

---

## Features to Explore

- 💬 Chat in real-time
- 📊 Watch statistics update
- 📝 View conversation history
- ⚡ Use quick command buttons
- 🗑️ Clear chat and start fresh

---

## Next Steps

1. **Explore**: Chat with the bot
2. **Read**: Check `WEB_APP_GUIDE.md`
3. **Customize**: Edit responses in `web_app.py`
4. **Deploy**: See `WEB_APP_GUIDE.md` production section

---

**Happy Chatting!** 🤖💬

For more info: See `WEB_APP_GUIDE.md`
