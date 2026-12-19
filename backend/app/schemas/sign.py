from pydantic import BaseModel, ConfigDict, Field


class SignCreate(BaseModel):
    concept: str = Field(min_length=1, max_length=150)
    malayalam_text: str = Field(min_length=1, max_length=255)
    english_gloss: str = Field(min_length=1, max_length=150)
    video_path: str | None = None
    category: str | None = Field(default=None, max_length=100)


class SignResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    concept: str
    malayalam_text: str
    english_gloss: str
    video_path: str | None
    category: str | None
    is_verified: bool