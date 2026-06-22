from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
from jobspy import scrape_jobs

app = FastAPI(title='Job Scraper')

class ScrapeRequest(BaseModel):
    search_term: str

@app.post('/scrape')
def scrape(req: ScrapeRequest):
    jobs = scrape_jobs(search_term=req.search_term, results_wanted=5)
    df = pd.DataFrame(jobs)
    table = df.to_markdown()
    return {'table': table, 'jobs': jobs.to_dict('records')}