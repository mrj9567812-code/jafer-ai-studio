"""Experimental Wan2.2 worker for a Hugging Face ZeroGPU Gradio Space.

This is a short-clip feasibility test, not a production service.
The model is loaded at module startup as required by ZeroGPU's execution model.
"""
import os
import tempfile

import gradio as gr
import spaces
import torch
from diffusers import AutoencoderKLWan, WanPipeline
from diffusers.utils import export_to_video

MODEL_ID = "Wan-AI/Wan2.2-TI2V-5B-Diffusers"
OUTPUT_DIR = tempfile.gettempdir()

# ZeroGPU documentation requires model placement at module level.
# The actual GPU is allocated for decorated functions.
vae = AutoencoderKLWan.from_pretrained(
    MODEL_ID,
    subfolder="vae",
    torch_dtype=torch.float32,
)
pipe = WanPipeline.from_pretrained(
    MODEL_ID,
    vae=vae,
    torch_dtype=torch.bfloat16,
)
pipe.to("cuda")


@spaces.GPU(duration=300)
def generate_preview(prompt: str, aspect_ratio: str, progress=gr.Progress()):
    """Generate a short feasibility-test clip, subject to ZeroGPU quota."""
    prompt = (prompt or "").strip()
    if len(prompt) < 8:
        raise gr.Error("Please enter a more detailed prompt (at least 8 characters).")
    if len(prompt) > 600:
        raise gr.Error("Please keep the prompt under 600 characters.")

    if aspect_ratio == "Portrait (9:16)":
        height, width = 704, 400
    elif aspect_ratio == "Square (1:1)":
        height, width = 576, 576
    else:
        height, width = 400, 704

    progress(0.1, desc="Preparing a 2-second test clip")
    # 49 frames at 24 fps is approximately 2 seconds.
    # Keep inference steps low for the free-tier feasibility test.
    with torch.inference_mode():
        result = pipe(
            prompt=prompt,
            height=height,
            width=width,
            num_frames=49,
            num_inference_steps=20,
            guidance_scale=5.0,
        )

    progress(0.9, desc="Encoding MP4")
    output_path = os.path.join(OUTPUT_DIR, "jafer_ai_preview.mp4")
    export_to_video(result.frames[0], output_path, fps=24)
    progress(1.0, desc="Preview ready")
    return output_path


with gr.Blocks(title="Jafer AI Studio — GPU test") as demo:
    gr.Markdown(
        "# Jafer AI Studio · First GPU model test\n"
        "Experimental Wan2.2 text-to-video worker. This test generates a **2-second preview**, "
        "not a 20-second video. Free GPU availability and runtime are limited."
    )
    prompt = gr.Textbox(
        label="Describe your video",
        placeholder="A cinematic view of a futuristic city at sunset...",
        lines=3,
        max_lines=5,
    )
    aspect = gr.Dropdown(
        choices=["Landscape (16:9)", "Portrait (9:16)", "Square (1:1)"],
        value="Landscape (16:9)",
        label="Aspect ratio",
    )
    button = gr.Button("Generate 2-second test", variant="primary")
    output = gr.Video(label="Generated preview")
    button.click(generate_preview, inputs=[prompt, aspect], outputs=output)
    gr.Markdown(
        "Model: [Wan2.2 TI2V-5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers) · "
        "[Worker setup](https://github.com/mrj9567812-code/jafer-ai-studio/tree/main/gpu-worker)"
    )

demo.queue()
demo.launch()
