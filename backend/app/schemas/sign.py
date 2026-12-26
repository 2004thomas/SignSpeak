from pydantic import BaseModel, ConfigDict, Field
from pydantic import model_validator
from pydantic import field_validator

class SignCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")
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



class SignUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    concept: str | None = Field(
        default=None,
        min_length=1,
        max_length=150,
    )
    malayalam_text: str | None = Field(
        default=None,
        min_length=1,
        max_length=255,
    )
    english_gloss: str | None = Field(
        default=None,
        min_length=1,
        max_length=150,
    )
    video_path: str | None = None
    category: str | None = Field(default=None, max_length=100)

    

    @field_validator(
        "concept",
        "malayalam_text",
        "english_gloss",
    )
    @classmethod
    def reject_null_required_fields(cls, value):
        if value is None:
            raise ValueError("This field cannot be null")
        return value

    @field_validator("concept", "malayalam_text", "english_gloss")
    @classmethod
    def reject_blank_required_fields(cls, value):
        if not value.strip():
            raise ValueError("This field cannot be blank")
        return value

    @classmethod
    def validate_non_empty_update(cls, values):
        if not values:
            raise ValueError("At least one field must be provided")
        return values
    
    @model_validator(mode="after")
    def check_at_least_one_field(self):
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")
        return self