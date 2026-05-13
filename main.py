import os
from dotenv import load_dotenv
from langchain_ollama import OllamaLLM
from core.profiler import LatencyCallbackHandler
from core.tracker import calculate_token_distribution

# Load configurations
load_dotenv()

def run_profiler():
    model_name = os.getenv("MODEL_NAME", "llama3.2:3b")
    
    # Initialize our custom profiler
    profiler = LatencyCallbackHandler()
    
    # Initialize the LLM with streaming enabled and our callback
    llm = OllamaLLM(
        model=model_name,
        temperature=0.1,
        streaming=True,
        callbacks=[profiler]
    )

    print(f"🚀 Profiler Active using {model_name}")
    print("Type your prompt to analyze performance (or 'exit' to stop)\n")

    while True:
        user_prompt = input("👤 User: ")
        if user_prompt.lower() in ['exit', 'quit']:
            break

        print("\n🤖 Assistant: ", end="", flush=True)
        
        # Capture the full response for token analysis
        full_response = ""
        
        # We use the stream method to see tokens as they arrive
        for chunk in llm.stream(user_prompt):
            print(chunk, end="", flush=True)
            full_response += chunk
        
        print("\n" + "="*40)
        print("📊 PERFORMANCE REPORT")
        print("="*40)
        
        # Calculate Token Distribution
        stats = calculate_token_distribution(user_prompt, full_response)
        
        # Display Final Summary
        print(f"🔹 Prompt Tokens:      {stats['prompt_tokens']}")
        print(f"🔹 Completion Tokens:  {stats['completion_tokens']}")
        print(f"🔹 Token Ratio (P:C):  {stats['ratio']}")
        
        # Calculate Throughput (Tokens Per Second)
        # Note: (end_time - first_token_time) is the generation phase
        gen_time = profiler.end_time - profiler.first_token_time
        if gen_time > 0:
            tps = stats['completion_tokens'] / gen_time
            print(f"🔹 Throughput (TPS):   {tps:.2f} tokens/sec")
        
        print("="*40 + "\n")
        
        # Reset profiler for the next turn
        profiler.token_count = 0 

if __name__ == "__main__":
    run_profiler()