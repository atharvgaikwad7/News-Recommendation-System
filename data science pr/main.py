from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from recommender import recommend

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def home():
    return {"message": "News Recommendation API (MIND Dataset)"}

class NewsInput(BaseModel):
    news_id: str

@app.post("/recommend")
def get_recommendations(data: NewsInput):
    results = recommend(data.news_id)
    return {"recommendations": results}