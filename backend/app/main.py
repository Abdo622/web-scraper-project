from fastapi import FastAPI

app = FastAPI(
    title="Web Scraper",
    version="0.1.0"
)

BASE_URL = "http://127.0.0.1:8000"

@app.on_event("startup")
async def show_server_urls():
    print("\n🚀 Web Scraper API is running")
    print(f"🌐 Home Page: {BASE_URL}/")
    print(f"✅ Health Check: {BASE_URL}/health")
    print(f"📘 API Docs: {BASE_URL}/docs\n")


@app.get("/")
def root():
    return {
        "message": "Web Scraper API",
        "home_url": f"{BASE_URL}/",
        "health_url": f"{BASE_URL}/health",
        "docs_url": f"{BASE_URL}/docs"
    }


@app.get("/health")
@app.get("/HEALTH")
def health_check():
    return {
        "status": "OK",
        "message": "Backend is running successfully.",
        "home_url": f"{BASE_URL}/",
        "health_url": f"{BASE_URL}/health",
        "docs_url": f"{BASE_URL}/docs"
    }