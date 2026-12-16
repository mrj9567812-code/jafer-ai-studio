"""Starter video-agent planner.

This first version turns a prompt into a simple timed storyboard.
It does not generate video yet; a cloud GPU provider is connected in a later phase.
"""
from app.schemas import Scene, StoryboardRequest, StoryboardResponse


def build_storyboard(request: StoryboardRequest) -> StoryboardResponse:
    scene_count = min(4, request.duration_seconds)
    base_duration, remainder = divmod(request.duration_seconds, scene_count)

    scene_directions = [
        ("Establish the setting and introduce the main subject.", "Wide establishing shot, gentle forward movement."),
        ("Show the main action or reveal.", "Medium shot with a smooth tracking movement."),
        ("Develop the visual moment with rich environmental detail.", "Closer cinematic shot with controlled movement."),
        ("Finish with a memorable closing composition.", "Slow pull-back and a clean final frame."),
    ]

    scenes = []
    for index in range(scene_count):
        visual, camera = scene_directions[index]
        duration = base_duration + (1 if index < remainder else 0)
        scenes.append(
            Scene(
                scene_number=index + 1,
                duration_seconds=duration,
                visual_direction=f"{visual} Creative brief: {request.prompt}",
                camera_direction=camera,
            )
        )

    return StoryboardResponse(
        prompt=request.prompt,
        total_duration_seconds=request.duration_seconds,
        aspect_ratio=request.aspect_ratio,
        scenes=scenes,
    )
