def detect_incident(path):
    path = path.lower()

    if "fire" in path:
        return {"type": "Fire"}
    elif "accident" in path:
        return {"type": "Accident"}
    elif "fight" in path:
        return {"type": "Violence"}
    else:
        return {"type": "Unknown"}