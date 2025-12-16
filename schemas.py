from pydantic import BaseModel

#Request model
class PromptRequest(BaseModel):
    prompt: str
    max_length: int = 100

#Response model
class PromptResponse(BaseModel):
    generated_text:str