from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.agent import build_storyboard
from app.schemas import StoryboardRequest, StoryboardResponse

app = FastAPI(
    title="Jafer AI Studio API",
    description="API foundation for the Jafer AI Studio video-generation agent.",
    version="0.1.0",
)

# Restrict this to the deployed frontend domain before production.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok", "service": "jafer-ai-studio-api"}


@app.post("/api/v1/storyboard", response_model=StoryboardResponse)
def create_storyboard(request: StoryboardRequest):
    """Plan a video as timed scenes. No video is rendered in this starter phase."""
    return build_storyboard(request)
