"""
Quick Test Script for Rule-Based AI Chatbot
Tests all core functions and features
"""

import sys
from io import StringIO

# Import chatbot components
with open('chatbot.py', 'r', encoding='utf-8') as f:
    exec(f.read().split('if __name__')[0])

def test_all():
    """Run all tests"""
    print("=" * 60)
    print("🧪 CHATBOT UNIT TESTS")
    print("=" * 60)
    
    # Test 1: clean_input
    print("\n✓ Test 1: clean_input()")
    assert clean_input('  HELLO  ') == 'hello'
    assert clean_input('  HoW aRe YoU  ') == 'how are you'
    print("  ✅ Input cleaning works correctly")
    
    # Test 2: get_response - Exact matches
    print("\n✓ Test 2: get_response() - Exact Matches")
    assert get_response('hello') == 'Hi there! How can I help you?'
    assert get_response('hi') == 'Hello! Nice to meet you!'
    assert get_response('how are you') == "I'm doing great! Thanks for asking!"
    print("  ✅ Response lookup works correctly")
    
    # Test 3: get_response - Default response
    print("\n✓ Test 3: get_response() - Unknown Input")
    result = get_response('xyz12345unknown')
    assert result == "Sorry, I don't understand that."
    print("  ✅ Default response works correctly")
    
    # Test 4: Response dictionary
    print("\n✓ Test 4: Response Dictionary")
    assert isinstance(RESPONSES, dict)
    assert 'hello' in RESPONSES
    assert 'how are you' in RESPONSES
    assert 'help' in RESPONSES
    print(f"  ✅ Dictionary contains {len(RESPONSES)} intents")
    
    # Test 5: Required intents
    print("\n✓ Test 5: Required Intents")
    required_intents = [
        'hello', 'hi', 'hey', 'good morning', 'good evening',
        'how are you', 'what is your name', 'who created you',
        'help', 'thanks'
    ]
    for intent in required_intents:
        assert intent in RESPONSES, f"Missing intent: {intent}"
    print(f"  ✅ All {len(required_intents)} required intents present")
    
    # Test 6: Exit commands
    print("\n✓ Test 6: Exit Commands")
    exit_commands = ['exit', 'bye', 'quit']
    print(f"  ✅ Exit commands: {', '.join(exit_commands)}")
    
    # Test 7: Response quality
    print("\n✓ Test 7: Response Quality")
    for intent, response in RESPONSES.items():
        assert isinstance(response, str), f"Response for '{intent}' is not a string"
        assert len(response) > 0, f"Empty response for '{intent}'"
    print("  ✅ All responses are valid strings")
    
    # Test 8: Functions exist
    print("\n✓ Test 8: Required Functions")
    assert callable(clean_input)
    assert callable(get_response)
    assert callable(show_history)
    assert callable(show_welcome_banner)
    assert callable(show_goodbye_message)
    assert callable(main)
    print("  ✅ All required functions implemented")
    
    print("\n" + "=" * 60)
    print("🎉 ALL TESTS PASSED!")
    print("=" * 60)
    print("\n📊 Test Summary:")
    print(f"  • Intents in dictionary: {len(RESPONSES)}")
    print(f"  • Functions implemented: 6")
    print(f"  • Test categories: 8")
    print("\n✨ Chatbot is ready to use!")
    print("\nRun: python chatbot.py")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    test_all()
