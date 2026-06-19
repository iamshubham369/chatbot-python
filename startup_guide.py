#!/usr/bin/env python
"""
Rule-Based AI Chatbot - Web Application
Complete Ready-to-Run Setup

Run this script to get started:
    python startup_guide.py

Or run the web app directly:
    python web_app.py
    then open: http://localhost:5000
"""

import os
import sys

print("\n" + "=" * 70)
print("🤖 RULE-BASED AI CHATBOT - WEB APPLICATION")
print("=" * 70)
print()

# Check Python version
print("✓ Python Version Check")
if sys.version_info >= (3, 6):
    print(f"  ✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
else:
    print(f"  ❌ Python 3.6+ required (found {sys.version_info.major}.{sys.version_info.minor})")
    sys.exit(1)

print()

# Check Flask installation
print("✓ Flask Installation Check")
try:
    import flask
    print(f"  ✅ Flask {flask.__version__} is installed")
except ImportError:
    print("  ❌ Flask not found. Install with: pip install -r requirements.txt")
    sys.exit(1)

print()

# Check project files
print("✓ Project Files Check")
required_files = [
    "web_app.py",
    "templates/index.html",
    "requirements.txt",
    "WEB_APP_GUIDE.md",
    "WEB_QUICKSTART.md"
]

all_exist = True
for file in required_files:
    if os.path.exists(file):
        print(f"  ✅ {file}")
    else:
        print(f"  ❌ {file} - MISSING")
        all_exist = False

if not all_exist:
    print("\n  Some files are missing!")
    sys.exit(1)

print()
print("=" * 70)
print("✅ ALL CHECKS PASSED - READY TO RUN!")
print("=" * 70)
print()

print("Quick Start Guide:")
print()
print("1️⃣  Start the Web Server:")
print("   python web_app.py")
print()
print("2️⃣  Open in Browser:")
print("   http://localhost:5000")
print()
print("3️⃣  Stop Server:")
print("   Press Ctrl+C in terminal")
print()

print("-" * 70)
print()
print("📚 Documentation:")
print("  • WEB_QUICKSTART.md    → 2-minute quick start")
print("  • WEB_APP_GUIDE.md     → Complete web app guide")
print("  • WEB_APP_UPDATE.md    → What's new in web version")
print("  • README.md            → Full project documentation")
print()

print("🔧 Version Comparison:")
print("  • Terminal: python chatbot.py")
print("  • Web:      python web_app.py")
print()

print("=" * 70)
print()
print("🚀 READY TO GO! Run: python web_app.py")
print()
print("=" * 70)
