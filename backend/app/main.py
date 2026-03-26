from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from apscheduler.schedulers.background import BackgroundScheduler
from app.scrapers import run_all_scrapers
import app.models

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Rekry API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


scheduler = BackgroundScheduler()
scheduler.add_job(run_all_scrapers, "cron", hour=3, minute=0)
scheduler.start()

@app.get("/")
def root():
    return {"status": "ok"}