from fastapi import FastAPI
from jobfeed.feed import search,load
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the job feed API home route!"}

@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None):
    data = load()
    results = search(data,city=city, role_contains=q)
    return results