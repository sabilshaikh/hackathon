from fastapi import FastAPI
from pydantic import BaseModel

from utils import process_text
from triage import classify_emergency, calculate_priority, generate_response
from database import save_incident, get_all_incidents

app = FastAPI(title="AI Emergency Triage Engine")


class Message(BaseModel):
    message: str


@app.get("/")
def home():
    return {"status": "Triage Engine Running"}


@app.post("/analyze")
def analyze(msg: Message):
    text = msg.message

    # Step 1: Language + Translation
    processed = process_text(text)

    # Step 2: Classification
    emergency_type, severity = classify_emergency(processed["translated"])

    # Step 3: Priority
    priority = calculate_priority(severity, text)

    # Step 4: Response
    response = generate_response(emergency_type)

    result = {
        "original": processed["original"],
        "language": processed["language"],
        "translated": processed["translated"],
        "type": emergency_type,
        "severity": severity,
        "priority": priority,
        "response": response
    }

    # Step 5: Save to DB
    save_incident(result)

    return result


@app.get("/incidents")
def incidents():
    data = get_all_incidents()
    return {"data": data}
