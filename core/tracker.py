def calculate_token_distribution(prompt: str, response: str):
    """
    Simulates Llama 3.2 tokenization using a standard 1.3x expansion factor.
    In a high-end production setup, you would load the specific tokenizer.json here.
    """
    # Llama 3.2 (BPE) roughly translates 1000 words into 1300-1400 tokens
    prompt_tokens = len(prompt.split()) * 1.35
    completion_tokens = len(response.split()) * 1.35
    
    total = prompt_tokens + completion_tokens
    
    return {
        "prompt_tokens": round(prompt_tokens),
        "completion_tokens": round(completion_tokens),
        "total_tokens": round(total),
        "ratio": f"{round(prompt_tokens)}:{round(completion_tokens)}"
    }