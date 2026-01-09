import { useState, useEffect } from 'react'
import axios from 'axios'

// In a real app, use environment variables.
// For Docker Compose, this will often need to point to localhost if accessed from browser
// but if we use Nginx reverse proxy it would be relative.
// For this simple demo, we'll try to guess or let the user config.
// If running in docker-compose, the browser machine can access backend at localhost:8000
const API_URL = 'http://localhost:8000';

function App() {
    const [news, setNews] = useState(null)
    const [loading, setLoading] = useState(false)

    const fetchNews = async () => {
        setLoading(true)
        try {
            const response = await axios.get(`${API_URL}/news`)
            setNews(response.data)
        } catch (error) {
            console.error("Error fetching news:", error)
            alert("Failed to connect to backend. Is it running?")
        } finally {
            setLoading(false)
        }
    }

    return (
        <div className="container">
            <h1>Live News Sentiment</h1>
            <div className="card">
                <button onClick={fetchNews} disabled={loading}>
                    {loading ? 'Analyzing...' : 'Get Latest News Analysis'}
                </button>

                {news && (
                    <div className="result">
                        <h2>{news.headline}</h2>
                        <div className={`sentiment ${news.sentiment.toLowerCase()}`}>
                            Sentiment: <strong>{news.sentiment}</strong> (Score: {news.polarity.toFixed(2)})
                        </div>
                    </div>
                )}
            </div>
        </div>
    )
}

export default App
