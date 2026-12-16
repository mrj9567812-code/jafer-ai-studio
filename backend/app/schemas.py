from pydantic import BaseModel, Field, field_validator


class StoryboardRequest(BaseModel):
    prompt: str = Field(min_length=8, max_length=1200)
    duration_seconds: int = Field(default=20, ge=1, le=20)
    aspect_ratio: str = Field(default="16:9")

    @field_validator("prompt")
    @classmethod
    def prompt_must_not_be_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Please describe the video you want to create.")
        return value

    @field_validator("aspect_ratio")
    @classmethod
    def supported_aspect_ratio(cls, value: str) -> str:
        allowed = {"16:9", "9:16", "1:1"}
        if value not in allowed:
            raise ValueError(f"Aspect ratio must be one of: {', '.join(sorted(allowed))}")
        return value


class Scene(BaseModel):
    scene_number: int
    duration_seconds: int
    visual_direction: str
    camera_direction: str


class StoryboardResponse(BaseModel):
    prompt: str
    total_duration_seconds: int
    aspect_ratio: str
    scenes: list[Scene]
    status: str = "storyboard_ready"
