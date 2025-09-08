def classify_message(message):
    msg = message.lower()
    if any(word in msg for word in ["sad", "depressed", "alone", "hopeless"]):
        return "negative"
    elif any(word in msg for word in ["happy", "excited", "good", "great"]):
        return "positive"
    else:
        return "neutral"
