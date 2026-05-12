def classify_emergency(text: str):
    text = text.lower()

    if any(word in text for word in ["fire", "burn", "smoke"]):
        return "fire", "high"

    elif any(word in text for word in ["accident", "injury", "blood", "hurt"]):
        return "medical", "high"

    elif any(word in text for word in ["robbery", "attack", "thief", "gun"]):
        return "police", "high"

    elif any(word in text for word in ["help", "urgent"]):
        return "other", "medium"

    return "other", "low"


def calculate_priority(severity: str, text: str):
    score = 0

    if severity == "high":
        score += 10
    elif severity == "medium":
        score += 5

    # panic keywords boost
    if any(word in text.lower() for word in ["help", "urgent", "immediately"]):
        score += 3

    if score >= 12:
        return "HIGH"
    elif score >= 6:
        return "MEDIUM"
    return "LOW"


def generate_response(emergency_type: str):
    responses = {
        "fire": "🔥 Move outside immediately. Avoid smoke. Help is on the way.",
        "medical": "🚑 Stay calm. Provide first aid if possible. Help is coming.",
        "police": "🚓 Stay safe. Authorities have been alerted.",
        "other": "⚠️ Your request has been received. Help is on the way."
    }

    return responses.get(emergency_type, responses["other"])
