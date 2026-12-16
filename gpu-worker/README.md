---
title: Jafer AI Studio GPU Worker
emoji: 🎬
colorFrom: purple
colorTo: blue
sdk: gradio
app_file: app.py
pinned: false
---

# Jafer AI Studio — experimental GPU worker

This folder is intended to be copied into a Hugging Face Gradio Space with **ZeroGPU** selected in the Space hardware settings.

## Important limits

- This is an experimental proof-of-concept, not a production video API.
- The first test is deliberately limited to a **2-second, 24-fps clip** to test whether the free GPU time is sufficient.
- Hugging Face documents 5 minutes of daily ZeroGPU time for free accounts. Its quota and queue are not enough to promise three daily 20-second videos per visitor.
- Wan2.2 TI2V-5B's model card reports that a 5-second 720p clip can take under 9 minutes on a single consumer GPU without additional optimization. The first run may therefore time out or exceed the available quota.
- A free ZeroGPU Space requires an eligible Hugging Face account; current requirements include a verified email and an account older than 30 days.
- Never use a free notebook or Space as a way to bypass provider usage rules.

## Create the Space

1. Create a Hugging Face account at https://huggingface.co/join.
2. Open https://huggingface.co/new-space.
3. Choose Gradio SDK and create a Space.
4. In Space Settings, select ZeroGPU hardware if your account is eligible.
5. Upload the files from this folder: `README.md`, `app.py`, and `requirements.txt`.
6. Wait for the Space to build, then test a short prompt.

The model weights are downloaded from `Wan-AI/Wan2.2-TI2V-5B-Diffusers`. The first startup can take time and needs sufficient persistent disk/cache.

## Model and license

Wan2.2 TI2V-5B Diffusers is listed under Apache-2.0 on its model page. Review the model card and license before commercial use:
https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers

## Next integration step

After a successful Space test, connect the frontend to the Space using a server-side integration. Do not expose Hugging Face tokens in browser JavaScript. Add user authentication, rate limiting, moderation, storage, and spend/usage controls before opening generation to the public.
