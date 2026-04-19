from fastapi import FastAPI
import schedule
import time
import threading

from scraper import scrape_jobs
from database import save_jobs, load_jobs
from notifier import send_email

app = FastAPI()

def filter_jobs(jobs):
    keywords = ["developer", "python", "backend"]
    return [
        job for job in jobs
        if any(k.lower() in job["title"].lower() for k in keywords)
    ]

def job_pipeline():
    jobs = scrape_jobs()
    filtered = filter_jobs(jobs)

    save_jobs(filtered)
    send_email(filtered)

    print("Jobs updated and alerts sent!")

def run_scheduler():
    schedule.every(1).hours.do(job_pipeline)

    while True:
        schedule.run_pending()
        time.sleep(10)

threading.Thread(target=run_scheduler, daemon=True).start()

@app.get("/")
def home():
    return {"message": "Job Scraper API Running"}

@app.get("/jobs")
def get_jobs():
    return load_jobs()

@app.get("/run")
def run_now():
    job_pipeline()
    return {"message": "Pipeline executed manually"}
