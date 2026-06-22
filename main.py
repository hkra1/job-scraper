from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd

app = FastAPI(title="Job Scraper")

class Job(BaseModel):
    title: str
    company: str
    posting_link: str
    apply_link: str
    description: str

@app.post("/scrape")
async def scrape_jobs(query: str, location: str = "Remote"):
    # TODO: Integrate JobSpy or Playwright
    jobs = [{"title": "Sample", "company": "TechCo", "posting_link": "https://example.com"}]
    df = pd.DataFrame(jobs)
    return {"jobs": df.to_dict(orient="records")}
