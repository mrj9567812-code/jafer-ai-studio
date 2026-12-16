# Jafer AI Studio

An AI video-generation platform in development. The project will use an agent workflow and open-source video models running on cloud GPUs.

## Current status

**Phase 1 foundation:** Next.js frontend and FastAPI backend are scaffolded. The first agent endpoint creates a timed storyboard from a text prompt. It does not render video yet.

## Project structure

- `frontend/` — Next.js user interface
- `backend/` — FastAPI service and agent planner
- `docs/` — architecture and deployment notes

## Run locally

### Backend

Python 3.10+ is recommended.

```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Health check: http://localhost:8000/health

### Frontend

Use Node.js 20+.

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:3000.

The frontend calls the backend at `http://localhost:8000` by default. Set `NEXT_PUBLIC_API_URL` when deploying.

## Planned next phases

1. Connect a cloud GPU inference provider.
2. Integrate a compatible open-source video model after checking its license and hardware requirements.
3. Add asynchronous generation jobs and status polling.
4. Combine rendered clips with FFmpeg to create videos up to 20 seconds.
5. Add authentication, daily usage limits, storage, and deployment hardening.

## Security

Never commit API keys, cloud credentials, database passwords, or user secrets. Use environment variables and server-side secrets in deployment.
