from transformers import AutoTokenizer, GPT2LMHeadModel
import os
import torch
from dotenv import load_dotenv

load_dotenv()
checkpoint = os.getenv("model_checkpoint")

tokenizer = AutoTokenizer.from_pretrained(checkpoint)
model = GPT2LMHeadModel.from_pretrained(checkpoint)

def generate_text(prompt: str, max_length: int = 100)-> str:
    inputs = tokenizer(
     prompt,
     return_tensors="pt"
    )

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_length=max_length,
            temperature=0.7,
            top_k=50,
            top_p=0.95)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)
    