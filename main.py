import os
from fastapi import FastAPI, HTTPException, Depends, Header
from dotenv import load_dotenv
from model import generate_text
from utils import prepare_prompt
from schemas import PromptRequest, PromptResponse
from asyncio import to_thread


load_dotenv()
api_key = os.getenv("api_key")

app = FastAPI(
    title = "Casual GPT API",
    description="Async FastAPI serving a GPT model with API key protection",
    version="1.0"   
)

async def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != api_key:
        raise HTTPException(status_code=401, detail="Unathorized")
    return True

@app.post("/generate")
async def generate(request: PromptRequest, authorized: bool = Depends(verify_api_key)):
    prompt = prepare_prompt(request.prompt, max_length=500)
    generated_text = await to_thread(generate_text, prompt, request.max_length)
    return PromptResponse(generated_text=generated_text)

@app.get("/health")
async def health_check():
    return {"status": "ok"}
