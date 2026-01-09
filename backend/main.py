from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from textblob import TextBlob
import random

app = FastAPI()

# Enable CORS for frontend communication
# In a real production app, you would restrict 'allow_origins' to your specific frontend domain.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for this demo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class NewsRequest(BaseModel):
    text: str

@app.get("/")
def read_root():
    return {"message": "Live News Sentiment API is running"}

@app.post("/analyze")
def analyze_sentiment(news: NewsRequest):
    blob = TextBlob(news.text)
    polarity = blob.sentiment.polarity
    
    # Determine sentiment label
    if polarity > 0.1:
        sentiment = "Positive"
    elif polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
        
    return {
        "text": news.text,
        "polarity": polarity,
        "sentiment": sentiment
    }

# Mock endpoint to simulate fetching live news
@app.get("/news")
def get_news():
    headlines = [
        "Tech market soars to new heights today.",
        "Local cat saves family from fire.",
        "Traffic delay causes major frustration downtown.",
        "New park opens with beautiful scenery.",
        "Storm warning issued for the weekend."
    ]
    selected_news = random.choice(headlines)
    blob = TextBlob(selected_news)
    polarity = blob.sentiment.polarity
    
    if polarity > 0.1:
        sentiment = "Positive"
    elif polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return {
        "headline": selected_news,
        "sentiment": sentiment,
        "polarity": polarity
    }
