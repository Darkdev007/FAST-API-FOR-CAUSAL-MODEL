from typing import List

def clean_prompt(prompt: str) -> str:
    return " ".join(prompt.strip().split())

def truncate_prompt(prompt:str, max_length:int = 500) ->str:
    return prompt[:max_length]

def prepare_prompt(prompt:str, max_length: int = 500) ->str:
    cleaned = clean_prompt(prompt)
    truncated = truncate_prompt(cleaned, max_length)
    return truncated

    
    
