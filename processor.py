def classify_input(text: str):
    text = text.lower()

    if "overheat" in text or "voltage" in text:
        return "Technical Incident", "hardware,electrical"

    elif "failed" in text or "qa" in text:
        return "Quality Issue", "qa,failure"

    elif "delay" in text or "shipment" in text:
        return "Logistics Event", "delay,shipment"

    else:
        return "General Operational Note", "unclassified"
