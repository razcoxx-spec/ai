def get_response(user_input):
    # Simple rule-based demo
    if "sad" in user_input.lower():
        return "I'm sorry you're feeling sad. Remember, it's okay to feel this way. Would you like some coping tips?"
    elif "happy" in user_input.lower():
        return "That's great to hear! What made you feel happy?"
    else:
        return "I hear you. Tell me more about what's on your mind."
