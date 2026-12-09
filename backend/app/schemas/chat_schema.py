from pydantic import BaseModel


class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    answer: str
    model: str
    prompt_tokens: int | None
    completion_tokens: int | None
    total_duration: int | None