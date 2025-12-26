from fastapi import FastAPI
from database import engine, SessionLocal
from models import Base, OperationalInput
from processor import classify_input

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Maketronics Self-Organizing System")

@app.post("/submit")
def submit_input(text: str):
    db = SessionLocal()

    category, tags = classify_input(text)

    record = OperationalInput(
        raw_text=text,
        category=category,
        tags=tags
    )

    db.add(record)
    db.commit()
    db.refresh(record)
    db.close()

    return {
        "id": record.id,
        "raw_text": record.raw_text,
        "category": record.category,
        "tags": record.tags
    }

@app.get("/analytics")
def analytics():
    db = SessionLocal()
    records = db.query(OperationalInput.category).all()
    db.close()

    stats = {}
    for (category,) in records:
        stats[category] = stats.get(category, 0) + 1

    return stats
