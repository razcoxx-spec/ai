import json
import os
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

LOG_FILE = "logs/chat_history.json"

def generate_report(output_file="reports/progress_report.pdf"):
    if not os.path.exists(LOG_FILE):
        raise FileNotFoundError("No chat history found.")

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    os.makedirs("reports", exist_ok=True)
    doc = SimpleDocTemplate(output_file)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("TherapyBuddy Progress Report", styles["Title"]))
    elements.append(Spacer(1, 20))

    first = data[0]["sentiment"]
    last = data[-1]["sentiment"]

    elements.append(Paragraph(f"First recorded mood: <b>{first}</b>", styles["Normal"]))
    elements.append(Paragraph(f"Latest recorded mood: <b>{last}</b>", styles["Normal"]))
    elements.append(Spacer(1, 20))

    elements.append(Paragraph("Recent Chat History:", styles["Heading2"]))
    for entry in data[-5:]:  # last 5 chats
        msg = f"{entry['timestamp']} - User: {entry['user_message']} | Bot: {entry['bot_response']} | Mood: {entry['sentiment']}"
        elements.append(Paragraph(msg, styles["Normal"]))
        elements.append(Spacer(1, 10))

    doc.build(elements)
    return output_file

if __name__ == "__main__":
    path = generate_report()
    print(f"Report saved at: {path}")
