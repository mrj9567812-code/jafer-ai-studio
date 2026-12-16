# Jafer AI Studio architecture

## Request lifecycle

1. The Next.js client collects a text prompt, duration (1–20 seconds), and aspect ratio.
2. FastAPI validates the request.
3. The agent planner converts the prompt into timed scenes.
4. A generation orchestrator (next phase) will submit scene jobs to a cloud GPU worker.
5. The worker will run a compatible open-source video model.
6. FFmpeg will normalize and concatenate completed clips.
7. The finished MP4 will be stored in object storage and made available through an expiring download URL.

## Planned services

- **Web:** Next.js frontend, hosted separately from the GPU worker.
- **API:** FastAPI for authentication-aware requests, job creation, and status.
- **Agent:** Prompt interpretation, scene planning, and generation settings.
- **Queue:** A durable queue for long-running GPU jobs; generation must not run inside a short-lived web request.
- **GPU worker:** A cloud GPU instance that loads the selected model and processes queued scenes.
- **Media pipeline:** FFmpeg for clip normalization, audio handling, and final assembly.
- **Database:** Stores users, jobs, usage ledger, and output metadata.
- **Object storage:** Stores generated media with access controls and retention limits.

## Initial model evaluation

Evaluate Wan and LTX-family open models against:
- Commercial-use and redistribution license terms for the exact model checkpoint.
- GPU VRAM and runtime requirements.
- Maximum native clip duration and supported aspect ratios.
- Output quality, consistency between shots, and prompt adherence.
- Provider pricing, availability, and data retention.

Do not assume all checkpoints under a model family share the same license or requirements.

## Free usage design

The product target is three free generations per user per day. Enforce limits server-side using authenticated user IDs and an atomic usage ledger. Do not rely on browser local storage or a client-side counter. Add provider spend limits and abuse protection before public launch.

Free access depends on actual GPU/provider credits and capacity; it cannot be promised until the operating cost is funded.

## Current implementation boundary

The current API creates a storyboard only. It does not call a video model, rent a GPU, render clips, create accounts, or store user videos. Those capabilities are intentionally scheduled for later phases.
